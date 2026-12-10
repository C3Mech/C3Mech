"""Generate the public citation files from the compiler publication catalogue."""
import argparse
from pathlib import Path
import re
import sys

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'COMPILER'))
from c3mech_citation import render_citation_cff
from c3mech_data import CURRENT_CONFIGURATION_PATH, load_c3mech_configuration


def publication_details(paper, markdown=False, include_review=True):
    def italic(value):
        return f'*{value}*' if markdown else value

    if paper.publication_type == 'article':
        volume = paper.volume if not paper.issue else f'{paper.volume}({paper.issue})'
        pages = paper.article_number or f'{paper.start_page}–{paper.end_page}'
        return f'{italic(paper.journal)}, {volume}, {pages}.'
    details = italic(paper.preprint_server) + ' preprint.' if paper.preprint_server else 'Unpublished manuscript.'
    if paper.review_journal and include_review:
        details += ' Under review at ' + italic(paper.review_journal) + '.'
    return details


def short_reference(paper):
    author = paper.authors[0]
    authors = abbreviated_name(author) + (' et al.' if len(paper.authors) > 1 else '')
    year = f' ({paper.year})' if paper.year else ''
    title = paper.cff_title or paper.title
    if paper.role == 'corrigendum':
        # The preceding reference already identifies the article being corrected.
        title = re.sub(r'(?<=”) \[[^\[\]]+\]$', '', title)
    link = 'https://doi.org/' + paper.doi if paper.doi else paper.url
    if link:
        title = title.replace('[', r'\[').replace(']', r'\]')
        title = f'[{title}]({link})'
    return f'- {authors}{year}. {title}. {publication_details(paper, markdown=True)}'


def abbreviated_name(author):
    family, sep, initials = author.citation_name.partition(', ')
    return f'{initials} {family}' if sep else author.citation_name


def bibtex(paper):
    authors = ' and\n             '.join(
        f'{author.family_names}, {author.given_names}' for author in paper.authors)
    # Protect the model name and a journal abbreviation embedded in a title.
    # The bibliography style controls capitalization of the surrounding prose.
    title = re.sub(r'\bC3Mech(?:V\d+(?:\.\d+)*)?\b', r'{\g<0>}', paper.cff_title or paper.title)
    if paper.role == 'corrigendum':
        title = re.sub(r'\[([^][\d]+?) (?=\d)', r'[{\1} ', title)
    fields = {'author': authors, 'title': title, 'year': paper.year}
    entry_type = paper.publication_type
    if entry_type == 'article':
        fields.update(journal=paper.journal, volume=paper.volume, number=paper.issue,
                      pages=paper.article_number or f'{paper.start_page}--{paper.end_page}')
    elif paper.preprint_server:
        entry_type = 'misc'
        fields['howpublished'] = paper.preprint_server + ' preprint'
        if paper.review_journal:
            fields['note'] = 'Under review at ' + paper.review_journal
    else:
        fields['note'] = publication_details(paper).rstrip('.')
    if paper.doi:
        fields['doi'] = paper.doi
    elif paper.url:
        fields['url'] = paper.url
    # Ampersands and percent signs in prose need escaping in TeX.
    lines = []
    for key, value in fields.items():
        if value is not None:
            value = str(value)
            if key not in ('doi', 'url'):
                value = value.replace('&', r'\&').replace('%', r'\%')
            lines.append(f'  {key} = {{{value}}}')
    return '@' + entry_type + '{' + paper.identifier + ',\n' + ',\n'.join(lines) + '\n}'


def replace_block(text, block, label='CITATIONS'):
    begin = f'<!-- BEGIN GENERATED {label} -->'
    end = f'<!-- END GENERATED {label} -->'
    if text.count(begin) != 1 or text.count(end) != 1 or text.index(begin) > text.index(end):
        raise ValueError(f'Expected one marked {label} block')
    return text.split(begin)[0] + begin + '\n\n' + block + '\n\n' + end + text.split(end)[1]


def citation_files():
    config = load_c3mech_configuration(CURRENT_CONFIGURATION_PATH)
    version = config.model.version
    release = ROOT / 'RELEASES' / ('V' + version)
    candidate = yaml.safe_load((release / 'release.yaml').read_text())['release_candidate']
    release_version = f'{version}-rc.{candidate}' if candidate else version
    # Present model-family credits before the papers specific to this update.
    # The catalogue already orders the family publication before its corrigenda.
    papers = sorted(config.header_citations, key=lambda paper: paper.role == 'minor_version_publication')
    entries = [bibtex(paper) for paper in papers]
    inline_bibtex = ('<details>\n<summary>BibTeX</summary>\n\n```bibtex\n'
                     + '\n\n'.join(entries) + '\n```\n\n</details>')
    references = '\n'.join(short_reference(paper) for paper in papers)
    files = {
        ROOT / 'CITATION.cff': render_citation_cff(config, release_version),
        release / 'c3mech.yaml': CURRENT_CONFIGURATION_PATH.read_text(encoding='utf-8'),
    }
    for readme in (ROOT / 'README.md', ROOT / 'RELEASES/DISTRIBUTION_README.md'):
        files[readme] = replace_block(readme.read_text(encoding='utf-8'),
                                      references + '\n\n' + inline_bibtex)
    # The release notes describe the publications specific to this update.
    notes = release / 'RELEASE_NOTES.md'
    entries = []
    for paper in papers:
        if paper.role == 'minor_version_publication':
            names = ', '.join(abbreviated_name(author) for author in paper.authors)
            year = f' ({paper.year})' if paper.year else ''
            details = publication_details(paper, markdown=True, include_review=False)
            doi = f' DOI: [{paper.doi}](https://doi.org/{paper.doi}).' if paper.doi else ''
            entries.append(f'{names}{year}. {paper.title}. {details}{doi}')
    notes_text = replace_block(notes.read_text(encoding='utf-8'), '\n\n'.join(entries))
    notice = ''
    if candidate:
        notice = '> **Preliminary release.**'
        for paper in papers:
            if paper.review_journal:
                author = paper.authors[0].family_names
                notice += f' The paper by {author} et al. is under review at *{paper.review_journal}*.'
    files[notes] = replace_block(notes_text, notice, 'RELEASE NOTICE')
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Report stale files without writing')
    args = parser.parse_args()
    stale = []
    for path, content in citation_files().items():
        if path.exists() and path.read_bytes() == content.encode('utf-8'):
            continue
        if args.check:
            stale.append(str(path.relative_to(ROOT)))
        else:
            path.write_bytes(content.encode('utf-8'))
    if stale:
        parser.exit(1, 'Run RELEASES/generate_citations.py to update: ' + ', '.join(stale) + '\n')


if __name__ == '__main__':
    main()

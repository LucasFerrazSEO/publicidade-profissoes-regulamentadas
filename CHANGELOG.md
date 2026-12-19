# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/): patch for note, article or link
fixes, minor for new councils, topics or a council's new norm, major for
changed ids, topics or file formats.

## [Unreleased]

### Removed

- The link to the author's agency at the end of each council. The official links of
  each norm are unchanged.

## [1.0.0] - 2026-12-18

### Added

- Advertising rules of 11 Brazilian professional councils, each
  with the norm in force and its official link, a status, article and note
  in Portuguese, English and Spanish for 8 topics (testimonials, before and
  after, prices and promotions, promise of results, paid ads and social
  media, online reviews, website and content, registration number), and
  practical SEO notes.
- A list of councils and norms evaluated and left out, with the reason.
- `data/regras.json` as the single source, `data/regras.csv` and
  `data/normas.csv` generated from it, and `scripts/build.py`, which
  validates the data and writes the tables of the three READMEs.
- A GitHub Actions workflow that runs `python scripts/build.py --check` on
  every push and pull request.

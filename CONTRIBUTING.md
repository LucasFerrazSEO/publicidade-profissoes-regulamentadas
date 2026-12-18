**English** · [Português (Brasil)](CONTRIBUTING.pt-BR.md)

# Contributing

Thanks for helping keep this list accurate. Corrections, norms a council
published or revised, and suggestions of councils to add are welcome
through [GitHub Issues](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas/issues)
or a pull request.

## Inclusion criteria

A council or a rule enters the list only if all of this is true:

1. It is a **Brazilian professional council** (federal level) whose norm
   governs how the profession advertises.
2. The norm can be **read in an official source**: the council's website,
   its norms system, a PDF it publishes or the Diário Oficial da União.
3. Each status is backed by **an article of the norm**. When the norm is
   silent, the status is "Not addressed".

Blog posts, agency guides and course material are not accepted as the
source of a rule.

## How to suggest a change

Open an issue or a pull request with:

- the council and the topic;
- the norm, the article and the link to the official text;
- what changed and since when (date of publication or of entry into
  force).

## Pull requests

1. Edit only `data/regras.json`. The README tables and the CSVs are
   generated.
2. Use a new kebab-case `id` for a new council. Existing ids do not
   change.
3. Write every note in all three languages (`pt`, `en`, `es`), with no `|`
   character.
4. Run `python scripts/build.py` and commit the files it changes.

## Rules for notes

- Say what the norm says, with the article. Mark any interpretation as
  this list's reading.
- Do not promise rankings, AI citation or any other result.
- No affiliate, agency or consultant links.
- This list is not legal advice; notes should not read as if it were.

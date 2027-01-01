# jouleon-encyclopedia

How each calculation of [Jouleon](https://github.com/jouleon/jouleon) works: what is calculated,
with which formulas, under which assumptions, and where they come from. Every article exists in
English and in German.

**Read it here: [English](articles/en/README.md) · [Deutsch](articles/de/README.md)**

Both apps, [jouleon-app](https://github.com/jouleon/jouleon-app) and
[jouleon-android](https://github.com/jouleon/jouleon-android), show the same articles: a book
symbol next to a result opens the article of the calculation that produced it.

## Files

| Path | Content |
|---|---|
| `articles/en/`, `articles/de/` | one Markdown file per article, same name in both languages; `README.md` is generated |
| `catalogue.json` | categories, order of the articles, the apps that show an article, and the source files it describes |
| `bundle/encyclopedia.json` | generated: all articles of both languages in one file, which the apps carry as a copy |
| `scripts/build.py` | checks the articles and writes the generated files (Python, standard library only) |
| `scripts/check.sh` | the same checks as CI |

## Change or add an article

1. Edit `articles/en/<id>.md` **and** `articles/de/<id>.md`. A new article also needs an entry in
   `catalogue.json`.
2. Run `python3 scripts/build.py`. It names every rule that is broken and writes the bundle.
3. Commit the articles together with the generated files.
4. In each app, copy the bundle with `scripts/encyclopedia.sh` of that repository. The apps work
   offline, so readers see the change with the next release of the app.

The id of an article is used in the code of both apps. Renaming or removing one needs a change
there first.

## Form of an article

The apps draw the text themselves, so only this part of Markdown is allowed:

- `# Title`, then one line `> summary`. The summary is what the app shows at the book symbol: plain
  text, at most 340 characters.
- Four sections with `##`: What is calculated, How it is calculated, Assumptions and limits, Sources
  (German: Was berechnet wird, Wie gerechnet wird, Annahmen und Grenzen, Quellen).
- Paragraphs, lists with `- `, `**bold**`, `` `code` ``, links to other articles as `[text](id.md)`,
  web addresses as `<https://…>`.
- Formulas as plain text with Unicode characters in a block between two lines of three backticks, at
  most 80 characters per line.
- No tables, pictures, HTML, numbered or nested lists.

Both languages have the same number of formulas and list items and the same links.

## Licence

AGPL-3.0-or-later, with a commercial licence available; see [LICENSING.md](LICENSING.md).

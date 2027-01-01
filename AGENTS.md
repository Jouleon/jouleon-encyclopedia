# jouleon-encyclopedia – agent notes

Articles about the calculations of Jouleon in English and German, shown by jouleon-app and
jouleon-android. Form, files and workflow: [README.md](README.md).

- **The code is the truth.** An article describes what `jouleon-core`, `jouleon-fem2d` or the core of
  jouleon-android really does, not what a textbook would do. Read the source files named in
  `catalogue.json` before you change an article, and update the article when that code changes.
- Name simplifications and missing effects in "Assumptions and limits". Do not promise accuracy that
  no test shows. No text may say that a limit of a standard is met.
- Every formula names its source, as the doc comments in the core do. Never invent a source or a
  datasheet value.
- SI units; temperatures in °C, temperature differences in K.
- German texts are wanted here, as an exception to the English-only rule of the organisation. Code,
  commits, issues and pull requests stay English.
- Write both languages in the same change, and never edit a generated file (`bundle/`,
  `articles/*/README.md`) by hand.
- The bundle is a contract with the apps: a new shape needs a new `BUNDLE_VERSION` and both apps.
- Check: `scripts/check.sh`.

Repository-wide rules: [AGENTS.md](https://github.com/jouleon/jouleon/blob/main/AGENTS.md).

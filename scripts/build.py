#!/usr/bin/env python3
"""Checks the articles and writes the generated files of the encyclopedia.

    python3 scripts/build.py           write bundle/encyclopedia.json and the lists of articles
    python3 scripts/build.py --check   change nothing, fail if a generated file is out of date

Only the standard library is used. The rules are explained in README.md.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGUAGES = ("en", "de")
APPS = {"desktop", "android"}
SECTIONS = {
    "en": [
        "What is calculated",
        "How it is calculated",
        "Assumptions and limits",
        "Sources",
    ],
    "de": [
        "Was berechnet wird",
        "Wie gerechnet wird",
        "Annahmen und Grenzen",
        "Quellen",
    ],
}
# Version of the shape of bundle/encyclopedia.json. The apps refuse another one.
BUNDLE_VERSION = 1
# The summary is the text that an app shows at the book symbol.
MAX_SUMMARY = 340
# Longest line of a formula block: readable on a phone with little scrolling.
MAX_FORMULA = 80
LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\n]+)\)")
SPAN = re.compile(r"`[^`\n]*`")

errors: list[str] = []


def error(where: str, what: str) -> None:
    errors.append(f"{where}: {what}")


def parse(lang: str, article: str, known: set[str]) -> dict | None:
    """Title, summary and body of one article; errors for everything an app cannot show."""
    path = ROOT / "articles" / lang / f"{article}.md"
    where = str(path.relative_to(ROOT))
    if not path.is_file():
        error(where, "missing")
        return None
    text = path.read_text(encoding="utf-8")
    head = re.match(r"# (.+)\n\n> (.+)\n\n(?=## )", text)
    if not head:
        error(where, "must start with '# title', a one-line '> summary' and the first section")
        return None
    title, summary = head.groups()
    body = text[head.end() :].strip() + "\n"
    if len(summary) > MAX_SUMMARY:
        error(where, f"summary has {len(summary)} characters, at most {MAX_SUMMARY}")
    if re.search(r"[*`\[]", summary):
        error(where, "the summary is shown as plain text: no markup in it")

    code = False
    blocks, sections, items, links = 0, [], 0, []
    for number, line in enumerate(body.split("\n"), text[: head.end()].count("\n") + 1):
        at = f"{where}:{number}"
        if line.startswith("```"):
            if line != "```":
                error(at, "a formula block starts with ``` alone")
            code = not code
            blocks += code
            continue
        if code:
            if len(line) > MAX_FORMULA:
                error(at, f"formula line has {len(line)} characters, at most {MAX_FORMULA}")
            continue
        if line.startswith("#"):
            if not line.startswith("## "):
                error(at, "only sections with '## ' are allowed")
            sections.append(line[3:])
        elif line.startswith("- "):
            items += 1
        elif re.match(r"\s|[*+>|]\s|\d+[.)]\s|\||---", line):
            error(at, "not in the allowed Markdown subset (see README.md)")
        plain = SPAN.sub("", line)
        if plain.count("`") or plain.count("**") % 2:
            error(at, "unbalanced ` or **")
        if re.search(r"(?<!\*)\*(?!\*)|!\[|\s__|<(?! |https://[^\s>]+>)", plain):
            error(at, "not in the allowed Markdown subset (see README.md)")
        for _, target in LINK.findall(plain):
            name = target.removesuffix(".md")
            if target == name or name not in known:
                error(at, f"link to an unknown article: {target}")
            elif name == article:
                error(at, "link to itself")
            links.append(name)
    if code:
        error(where, "formula block without an end")
    if sections != SECTIONS[lang]:
        error(where, f"sections must be {SECTIONS[lang]}, found {sections}")
    return {
        "title": title,
        "summary": summary,
        "body": body,
        "shape": (blocks, items, sorted(links)),
    }


def build() -> dict[Path, str]:
    """Contents of all generated files."""
    catalogue = json.loads((ROOT / "catalogue.json").read_text(encoding="utf-8"))
    categories, entries = catalogue["categories"], catalogue["articles"]
    ids = [e["id"] for e in entries]
    known = set(ids)
    if len(known) != len(ids):
        error("catalogue.json", "an article is listed twice")
    for lang in LANGUAGES:
        for path in sorted((ROOT / "articles" / lang).glob("*.md")):
            if path.stem not in known and path.name != "README.md":
                error(str(path.relative_to(ROOT)), "not listed in catalogue.json")

    articles = []
    for e in entries:
        if e["category"] not in {c["id"] for c in categories}:
            error("catalogue.json", f"{e['id']}: unknown category {e['category']}")
        if not e["apps"] or set(e["apps"]) - APPS:
            error("catalogue.json", f"{e['id']}: apps must be some of {sorted(APPS)}")
        if not e["code"]:
            error("catalogue.json", f"{e['id']}: no code file named")
        texts = {lang: parse(lang, e["id"], known) for lang in LANGUAGES}
        if None in texts.values():
            continue
        if texts["en"]["shape"] != texts["de"]["shape"]:
            error(
                e["id"],
                "the languages differ in formula blocks, list items or links: "
                f"{texts['en']['shape']} and {texts['de']['shape']}",
            )
        articles.append(
            {
                "id": e["id"],
                "category": e["category"],
                "apps": e["apps"],
                **{
                    key: {lang: texts[lang][key] for lang in LANGUAGES}
                    for key in ("title", "summary", "body")
                },
            }
        )

    bundle = {
        "version": BUNDLE_VERSION,
        "categories": [
            {"id": c["id"], "title": {lang: c[lang] for lang in LANGUAGES}} for c in categories
        ],
        "articles": articles,
    }
    files = {
        ROOT / "bundle" / "encyclopedia.json": json.dumps(bundle, ensure_ascii=False, indent=1)
        + "\n"
    }
    intro = {
        "en": "# Jouleon encyclopedia\n\nHow each calculation of Jouleon works. "
        "[Deutsch](../de/README.md)\n",
        "de": "# Jouleon-Enzyklopädie\n\nWie jede Rechnung von Jouleon funktioniert. "
        "[English](../en/README.md)\n",
    }
    for lang in LANGUAGES:
        out = [intro[lang]]
        for c in categories:
            out.append(f"## {c[lang]}\n")
            out.extend(
                f"- [{a['title'][lang]}]({a['id']}.md)"
                for a in articles
                if a["category"] == c["id"]
            )
            out.append("")
        files[ROOT / "articles" / lang / "README.md"] = "\n".join(out)
    return files


def main() -> int:
    if sys.argv[1:] not in ([], ["--check"]):
        print(__doc__)
        return 2
    files = build()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    stale = [p for p, text in files.items() if not p.is_file() or p.read_text("utf-8") != text]
    if "--check" in sys.argv:
        for p in stale:
            print(f"{p.relative_to(ROOT)} is out of date: run python3 scripts/build.py", file=sys.stderr)
        if stale:
            return 1
    for p in stale:
        p.parent.mkdir(exist_ok=True)
        p.write_text(files[p], encoding="utf-8")
    print(f"{sum(p.stem != 'README' for p in (ROOT / 'articles' / 'en').glob('*.md'))} articles are complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())

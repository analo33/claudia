#!/usr/bin/env python3
"""Rebuild the topic files of a newsletter knowledge base.

Usage:
    python3 build_topics.py <kb_dir>            rebuild <kb_dir>/temas/
    python3 build_topics.py <kb_dir> --ids      print every Gmail thread id already processed
    python3 build_topics.py <kb_dir> --status   print, per source file, entries and last date
    python3 build_topics.py <kb_dir> --sort     reorder the entries of every source file by date

<kb_dir>/README.md holds the topic vocabulary, one line per topic:
    - `slug` — Title: what goes in it.
Every other *.md in <kb_dir> (except novedades.md) is a source file:
    # Source name
    ...free text...
    ## YYYY-MM-DD · Email subject
    [Gmail](https://mail.google.com/mail/u/0/#all/<thread id>)
    - [tag, other-tag] Idea.
Writes <kb_dir>/temas/<slug>.md for every topic and <kb_dir>/temas/README.md (index).
Warns about unknown tags and entries with no Gmail link. Python 3.9 compatible.
"""

import os
import re
import sys

SKIP_FILES = {"README.md", "novedades.md"}
TOPIC_RE = re.compile(r"^- `([a-z0-9-]+)` — ([^:]+):\s*(.*)$")
ENTRY_RE = re.compile(r"^## (\d{4}-\d{2}-\d{2}) · (.+?)\s*$")
LINK_RE = re.compile(r"#all/([0-9A-Za-z]+)")
IDEA_RE = re.compile(r"^- \[([^\]]+)\]\s*(.+)$")
GMAIL = "https://mail.google.com/mail/u/0/#all/{}"


def read_topics(kb_dir):
    topics = []
    with open(os.path.join(kb_dir, "README.md"), encoding="utf-8") as f:
        for line in f:
            m = TOPIC_RE.match(line.rstrip("\n"))
            if m:
                topics.append((m.group(1), m.group(2).strip(), m.group(3).strip()))
    if not topics:
        sys.exit("No topics found in README.md (expected lines like: - `slug` — Title: description)")
    return topics


def read_sources(kb_dir):
    sources = []
    for name in sorted(os.listdir(kb_dir)):
        if not name.endswith(".md") or name in SKIP_FILES:
            continue
        path = os.path.join(kb_dir, name)
        title = name[:-3]
        entries = []
        current = None
        with open(path, encoding="utf-8") as f:
            for raw in f:
                line = raw.rstrip("\n")
                if line.startswith("# ") and not entries and current is None:
                    title = line[2:].strip()
                    continue
                m = ENTRY_RE.match(line)
                if m:
                    current = {"date": m.group(1), "subject": m.group(2), "id": None, "ideas": []}
                    entries.append(current)
                    continue
                if current is None:
                    continue
                if current["id"] is None:
                    lm = LINK_RE.search(line)
                    if lm and line.startswith("[Gmail]"):
                        current["id"] = lm.group(1)
                        continue
                im = IDEA_RE.match(line)
                if im:
                    tags = [t.strip() for t in im.group(1).split(",") if t.strip()]
                    current["ideas"].append((tags, im.group(2).strip()))
        sources.append({"file": name, "title": title, "entries": entries})
    return sources


def md_link_text(text):
    return text.replace("[", "(").replace("]", ")")


def build(kb_dir):
    topics = read_topics(kb_dir)
    known = {slug for slug, _, _ in topics}
    sources = read_sources(kb_dir)
    by_topic = {slug: [] for slug in known}
    warnings = []

    for src in sources:
        for e in src["entries"]:
            if not e["id"]:
                warnings.append("{}: '{} · {}' has no [Gmail] link".format(src["file"], e["date"], e["subject"]))
            for tags, text in e["ideas"]:
                for tag in tags:
                    if tag not in known:
                        warnings.append("{}: unknown tag '{}' in '{} · {}'".format(src["file"], tag, e["date"], e["subject"]))
                        continue
                    by_topic[tag].append((e["date"], src["title"], text, e["subject"], e["id"]))

    out_dir = os.path.join(kb_dir, "temas")
    os.makedirs(out_dir, exist_ok=True)
    note = "<!-- Generado por build_topics.py a partir de las fichas de cada fuente. No editar a mano: se rehace en cada actualización. -->"

    for slug, title, desc in topics:
        items = sorted(by_topic[slug], key=lambda x: x[0], reverse=True)
        lines = ["# " + title, "", note, "", "Qué entra: " + desc, ""]
        if not items:
            lines.append("Todavía no hay ideas de este tema.")
        else:
            lines.append("{} ideas. La más reciente, del {}.".format(len(items), items[0][0]))
            year = None
            for date, source, text, subject, tid in items:
                if date[:4] != year:
                    year = date[:4]
                    lines += ["", "## " + year, ""]
                ref = "[{}]({})".format(md_link_text(subject), GMAIL.format(tid)) if tid else md_link_text(subject)
                lines.append("- **{} · {}** — {} · {}".format(date, source, text, ref))
        with open(os.path.join(out_dir, slug + ".md"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")

    # Remove topic files whose slug left the vocabulary.
    for name in os.listdir(out_dir):
        if name.endswith(".md") and name != "README.md" and name[:-3] not in known:
            os.remove(os.path.join(out_dir, name))

    idx = ["# Índice de temas", "", note, "", "| Tema | Ideas | Más reciente |", "|---|---|---|"]
    for slug, title, _ in topics:
        items = by_topic[slug]
        last = max(i[0] for i in items) if items else "—"
        idx.append("| [{}]({}.md) | {} | {} |".format(title, slug, len(items), last))
    idx += ["", "## Fuentes procesadas", "", "| Fuente | Correos | Desde | Hasta |", "|---|---|---|---|"]
    for src in sources:
        dates = [e["date"] for e in src["entries"]]
        idx.append("| [{}](../{}) | {} | {} | {} |".format(
            src["title"], src["file"], len(dates), min(dates) if dates else "—", max(dates) if dates else "—"))
    with open(os.path.join(out_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(idx) + "\n")

    total = sum(len(v) for v in by_topic.values())
    print("OK: {} sources, {} topic files, {} idea-topic links.".format(len(sources), len(topics), total))
    for w in warnings:
        print("WARNING: " + w)
    return 1 if warnings else 0


def sort_sources(kb_dir):
    """Rewrite every source file with its entries in date order (oldest first), header untouched."""
    for name in sorted(os.listdir(kb_dir)):
        if not name.endswith(".md") or name in SKIP_FILES:
            continue
        path = os.path.join(kb_dir, name)
        with open(path, encoding="utf-8") as f:
            lines = f.read().split("\n")
        header, blocks, current = [], [], None
        for line in lines:
            if ENTRY_RE.match(line):
                current = [line]
                blocks.append(current)
            elif current is None:
                header.append(line)
            else:
                current.append(line)
        if not blocks:
            continue
        blocks = [[l for l in b] for b in blocks]
        for b in blocks:
            while b and b[-1].strip() == "":
                b.pop()
        while header and header[-1].strip() == "":
            header.pop()
        blocks.sort(key=lambda b: ENTRY_RE.match(b[0]).group(1))
        out = "\n".join(header) + "\n\n" + "\n\n".join("\n".join(b) for b in blocks) + "\n"
        with open(path, "w", encoding="utf-8") as f:
            f.write(out)
    print("Sorted source files.")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    kb_dir = sys.argv[1]
    flag = sys.argv[2] if len(sys.argv) > 2 else None
    if flag == "--sort":
        sort_sources(kb_dir)
        return 0
    if flag == "--ids":
        for src in read_sources(kb_dir):
            for e in src["entries"]:
                if e["id"]:
                    print(e["id"])
        return 0
    if flag == "--status":
        for src in read_sources(kb_dir):
            dates = [e["date"] for e in src["entries"]]
            print("{}\t{}\t{} entries\tlast {}".format(
                src["file"], src["title"], len(dates), max(dates) if dates else "none"))
        return 0
    return build(kb_dir)


if __name__ == "__main__":
    sys.exit(main())

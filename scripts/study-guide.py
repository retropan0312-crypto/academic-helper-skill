#!/usr/bin/env python3
"""Generate a structured study guide from input notes or topics.

Usage:
    python scripts/study-guide.py < input.txt        # read from stdin
    python scripts/study-guide.py notes.txt           # read from file
    python scripts/study-guide.py --topics "Topic1, Topic2, Topic3"
"""

import sys
import re
import argparse
from datetime import datetime


def parse_args():
    parser = argparse.ArgumentParser(description="Generate a study guide")
    parser.add_argument("file", nargs="?", help="Input file with notes/topics")
    parser.add_argument("--topics", "-t", help="Comma-separated list of topics")
    parser.add_argument("--format", "-f", choices=["markdown", "latex"], default="markdown",
                        help="Output format (default: markdown)")
    parser.add_argument("--title", default="Study Guide",
                        help="Title of the study guide")
    return parser.parse_args()


def read_input(args):
    if args.topics:
        return [t.strip() for t in args.topics.split(",") if t.strip()]
    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            return f.read().strip()
    return sys.stdin.read().strip()


def guess_topics(text):
    """Try to identify topic headings from text (lines ending in : or all caps)."""
    lines = text.split("\n")
    topics = []
    for line in lines:
        stripped = line.strip()
        if stripped.endswith(":") and len(stripped) > 3:
            topics.append(stripped.rstrip(":"))
        elif stripped.isupper() and len(stripped) > 3:
            topics.append(stripped.title())
    return topics if topics else ["General Notes"]


def wrap_line(line, indent=0, width=72):
    """Simple word wrap for LaTeX output."""
    if not line.strip():
        return ""
    margin = " " * indent
    words = line.split()
    result = []
    current = margin
    for word in words:
        if len(current + " " + word) > width:
            result.append(current)
            current = margin + word
        else:
            current = (current + " " + word).strip()
    if current.strip():
        result.append(current)
    return "\n".join(result)


def render_markdown(guide):
    parts = [f"# {guide['title']}", f"*Generated: {guide['date']}*\n"]
    for section in guide["sections"]:
        parts.append(f"## {section['topic']}\n")
        for item in section["items"]:
            parts.append(f"### {item['concept']}")
            if item["definition"]:
                parts.append(f"**Definition:** {item['definition']}")
            if item["example"]:
                parts.append(f"> **Example:** {item['example']}")
            parts.append("")
    # Quick reference table
    parts.append("---\n## Quick Reference\n")
    parts.append("| Concept | Key Point |")
    parts.append("|---------|-----------|")
    for section in guide["sections"]:
        for item in section["items"][:3]:  # top 3 per topic
            parts.append(f"| {item['concept']} | {item.get('definition', '')[:60]} |")
    return "\n".join(parts)


def render_latex(guide):
    BS = "\\"  # literal backslash
    lines = [
        BS + "documentclass{article}",
        BS + "usepackage[margin=1in]{geometry}",
        BS + "usepackage{enumitem}",
        BS + "setlength{\\parindent}{0pt}",
        BS + "begin{document}",
        BS + "section*{" + guide["title"] + "}",
        BS + "noindent" + BS + "textit{Generated: " + guide["date"] + "}" + BS + BS + "[2em]",
    ]
    for section in guide["sections"]:
        lines.append(BS + "subsection*{" + section["topic"] + "}")
        for item in section["items"]:
            lines.append(BS + "textbf{" + item["concept"] + "}" + BS + BS)
            if item["definition"]:
                lines.append(wrap_line(item["definition"], indent=4) + BS + BS)
            if item["example"]:
                lines.append(BS + "[" + "4" + "]{Example:} "
                            + wrap_line(item["example"], indent=4) + BS + BS)
            lines.append(BS + "vspace{1em}")
    lines.append(BS + "end{document}")
    return "\n".join(lines)


def generate_guide(text, title="Study Guide"):
    """Parse input text into a structured study guide.

    Accepts either a list of topics or a block of text.
    """
    if isinstance(text, list):
        topics = text
        sections = [{"topic": t, "items": []} for t in topics]
    else:
        topics = guess_topics(text)
        sections = [{"topic": t, "items": []} for t in topics]

    guide = {
        "title": title,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "sections": sections,
    }
    return guide


def main():
    args = parse_args()
    raw = read_input(args)

    guide = generate_guide(raw, args.title)

    if args.format == "latex":
        output = render_latex(guide)
    else:
        output = render_markdown(guide)

    print(output)


if __name__ == "__main__":
    main()

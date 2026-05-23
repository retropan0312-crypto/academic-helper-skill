# Academic Helper — Claude Code Skill

A Claude Code skill for university coursework and academic tasks. Automatically triggered on requests like "summarize lecture notes", "create a cheat sheet", "APA citation", "help with statistics", etc.

## Features

- Summarize lecture notes & syllabus
- Generate exam cheat sheets
- Beginner-friendly concept explanations
- Bilingual (Chinese + English) support
- Statistics & R code help
- Java assignment guidance
- Academic writing assistance
- APA 7th & MLA 9th citation
- Study guide generation
- PDF / Word / Markdown analysis

## Installation

1. Place the `academic-helper` folder in `.claude/skills/` (global) or your project's `.claude/skills/`
2. Claude Code will auto-discover the skill

```
.claude/skills/academic-helper/
├── SKILL.md
├── references/
│   ├── citation.md
│   └── writing.md
└── scripts/
    └── study-guide.py
```

## Usage Examples

- "Summarize this syllabus" — course overview with grading, deadlines, policies
- "Create a cheat sheet for exam" — 1-2 page condensed notes
- "Explain p-value in simple terms" — analogy-first explanations
- "APA citation for this book" — properly formatted references
- "Generate a study guide" — structured topic-by-topic review
- "Help me with this R code" — stats concept + code walkthrough

## Files

- `SKILL.md` — Core skill definition with all workflows
- `references/citation.md` — APA 7th & MLA 9th quick reference
- `references/writing.md` — Academic writing structure and revision checklist
- `scripts/study-guide.py` — Study guide scaffolding script

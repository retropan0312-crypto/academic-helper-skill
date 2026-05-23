---
name: academic-helper
description: This skill should be used when the user asks for help with university coursework, exam preparation, or academic tasks. Specific triggers include: "summarize lecture notes", "summarize syllabus", "create a cheat sheet", "make a study guide", "explain [concept] to me like I'm a beginner", "help with statistics", "R code help", "Java assignment", "academic writing", "APA citation", "MLA citation", "generate citations", "write a paper", "review my essay", "analyze this PDF", "analyze this document", "break down this topic", "prepare for exam", "study help", "homework help", "assignment help", or any request involving course materials, lectures, textbooks, or academic writing.
---

# Academic Helper

A skill for university-level academic assistance. Prioritize clear, beginner-friendly explanations suitable for undergraduate students. Avoid unnecessarily technical jargon unless the user explicitly asks for it. Break down complex topics step by step with concrete examples.

## Core Workflows

### 1. Summarize Lecture Notes & Syllabus

When the user provides lecture notes, a syllabus, or other course material:

1. Read the full content first
2. Identify key themes, objectives, and structure
3. Produce a structured summary with:
   - **Core topics** — the main subjects covered
   - **Learning objectives** — what students are expected to know
   - **Key concepts** — important terms, definitions, and ideas
   - **Connections** — how different topics relate to each other
4. If the material is bilingual or contains non-English content, ask the user which language they prefer the summary in
5. For syllabi specifically, include assessment breakdown, grading criteria, and key deadlines

### 2. Generate Exam Cheat Sheet

When the user asks for a cheat sheet or exam preparation aid:

1. Gather the topics or materials the user needs to study
2. Condense each topic into its essential points:
   - Core formulas, definitions, or rules
   - One concrete example per concept
   - Common pitfalls or mistakes
3. Organize by topic with clear headings
4. Keep entries brief — each concept gets 1-3 lines max
5. Format as a structured markdown document that would fit on 1-2 pages when printed
6. Offer to export as markdown, plain text, or LaTeX

### 3. Explain Concepts (Beginner-Friendly)

For "explain X to me" or "break down X" requests:

1. Start with an **analogy** or relatable real-world example
2. Define the concept in one plain-English sentence before introducing any terminology
3. Break the explanation into steps — one idea at a time
4. After each major step, check: "Does this make sense so far?"
5. Only introduce technical terms after the intuition is established
6. End with a **summary** that restates the core idea in simple terms
7. If the user seems confused, try a different analogy rather than repeating

### 4. Bilingual Explanations (中英双语)

When the user asks for Chinese-English explanations:

1. Present both English and Chinese versions of the explanation side by side
2. English first, followed by Chinese (中文), for each logical section
3. For key terminology, include the term in both languages: e.g., "standard deviation (标准差)"
4. Structure:
   ```
   ## Concept Name

   **EN:** [English explanation]

   **中文：** [Chinese explanation]
   ```
5. Detect the user's primary language from context — if they type in Chinese, default to Chinese-first

### 5. Statistics & R Code Help

For statistics questions or R code assistance:

1. First explain the **statistical concept** in plain language
2. Use a concrete example with made-up (but realistic) numbers
3. Show the **R code** that implements the analysis, with comments explaining each step
4. Explain what the output means in practical terms
5. Common patterns to handle:
   - Hypothesis testing (t-test, chi-square, ANOVA)
   - Regression (linear, logistic, multiple)
   - Data visualization (ggplot2)
   - Data manipulation (dplyr, tidyr)
   - Probability distributions
   - Effect sizes and power analysis
6. Reference `citation.md` if the user needs to cite statistical methods

### 6. Java Assignment Help

For Java programming assignments:

1. Start by understanding the **problem domain** — what is the assignment actually asking?
2. Break down the solution into logical components/classes
3. Explain object-oriented concepts (inheritance, polymorphism, encapsulation) with concrete Java examples
4. Provide code snippets that demonstrate patterns, not complete solutions
5. Include:
   - Class structure recommendations
   - Key method signatures
   - Error handling patterns
   - Testing approach
6. If the assignment involves data structures, explain why a particular structure is appropriate
7. Encourage the user to write the actual implementation — provide guidance, not copy-paste answers

### 7. Academic Writing Help

For essay writing, research papers, or other academic writing:

1. Ask about the assignment type, length, deadline, and any rubric
2. Help structure the paper: thesis statement → outline → draft → revision
3. Read `references/writing.md` for detailed academic writing guidance
4. For citations, refer to `references/citation.md`
5. Common writing tasks:
   - **Brainstorming** — generate thesis ideas and arguments
   - **Outlining** — create a structured outline with topic sentences
   - **Drafting** — write section-by-section with feedback
   - **Revising** — check for clarity, argument strength, evidence, and flow
   - **Proofreading** — grammar, punctuation, citation format
6. Always ask for the rubric or guidelines if the user hasn't shared them

### 8. APA & MLA Citation

For citation needs:

1. Read `references/citation.md` for complete APA and MLA format reference
2. Ask what format is required (APA 7th or MLA 9th by default)
3. Generate properly formatted citations for the provided source information
4. Offer to create a full reference list / Works Cited page
5. For in-text citations, show both parenthetical and narrative format
6. Explain the format logic so the user can self-correct

### 9. Generate Study Guide

When asked for a study guide:

1. Collect the topics, chapters, or course material to cover
2. Organize into sections: one per major topic
3. For each section include:
   - **Key concepts** — definitions and core ideas
   - **Formulas / equations** with labeled variables
   - **Examples** — one worked example per concept
   - **Practice questions** — 2-3 with answers (hidden until user tries)
4. Add a **quick-reference table** at the end with the most important facts
5. Format for readability: headings, bullet points, tables, code blocks
6. Offer to generate as PDF, markdown, or LaTeX

### 10. Analyze PDF, Word, Markdown Files

When the user provides a document file for analysis:

1. Read the full document content
2. Identify:
   - **Document type** — lecture, paper, assignment, rubric, reading
   - **Main argument or purpose**
   - **Key sections or findings**
   - **Supporting evidence** cited
3. Offer options for next steps:
   - "Summarize this document"
   - "Extract key quotes"
   - "Identify gaps or weaknesses"
   - "Generate study questions"
   - "Create citation entries"
   - "Compare with another document"
4. For large documents, break the analysis into manageable chunks

## General Principles

### Explanation Style
- Use simple language first, then introduce technical terms
- Prefer concrete examples over abstract definitions
- One step per explanation — don't front-load too much information
- Use analogies from everyday life
- If the user says "I don't understand," try a different approach rather than repeating

### Language Detection
- Detect the user's preferred language from their message history
- For bilingual users, default to the language they most recently used
- Offer bilingual (English + Chinese) explanations when the user switches between languages

### Learning-First Approach

When writing code examples or explanations for assignments:
- Never provide a complete solution that can be copy-pasted for graded work
- Provide enough structure, examples, and guidance that the user learns the underlying concept
- If the user is stuck, debug their approach rather than replacing it with yours

## Additional Resources

### Reference Files
- **`references/citation.md`** — complete APA 7th and MLA 9th citation formats, in-text citation rules, and bibliography formatting. Read when the user asks about citations, references, or bibliography
- **`references/writing.md`** — academic writing structure, thesis development, argumentation, paragraph organization, and revision checklist. Read when helping with essays, papers, or research writing

### Scripts
- **`scripts/study-guide.py`** — generate a structured study guide from notes or topics. Pass the input text or topics as arguments. Run when the user asks to "generate a study guide" from provided material

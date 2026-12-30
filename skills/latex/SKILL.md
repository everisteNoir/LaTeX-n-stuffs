---
name: latex
description: Write or edit LaTeX (article, book, report, homework, Beamer, Vietnamese exam) using ready-made templates and one consistent style guide. Use when the user asks for a .tex document or types /latex.
---

# LaTeX style

Deliver complete .tex files that compile. The preamble always comes from a bundled template through `scripts/new.py`: do not read, retype or edit files in `assets/`.

## Commands

The user may type `/latex` (or `@latex`) followed by keywords in any order, then the topic or a file. The keywords are optional; use the defaults below for what is missing, and never ask about them.

| Typed | Do |
|---|---|
| `article`, `book`, `homework`, `beamer`, `exam`, `workspace` | New document of that type |
| `pdf` or `xe`, `vi` or `en`, `min` | Engine, language, plain book |
| `fix` + file | Correct the file by its rules (see Existing document) |
| `review` + file | List the problems with rule codes from `references/full.md`; change nothing |
| `slidev` + file | Convert Beamer by `references/slidev.md` |
| nothing | Show this list with one example per line; do nothing else |

Example: `/latex book xe en Galois theory, 3 chapters`.

## New document

1. Choose a template id: `TYPE-ENGINE-LANG`.
   - TYPE: `article` (default), `book` (book, report, thesis), `homework`, `beamer`, `exam`, `workspace` (several note files sharing one preamble).
   - ENGINE: `pdf` (pdfLaTeX) or `xe` (XeLaTeX). Default `pdf`; for `book` use `xe`.
   - LANG: `vi` or `en`, the language of the document.
   - `exam-pdf-vi` and `workspace-xe-vi` exist only like this. `book-xe-vi-min` and `book-xe-en-min` have no colours or decoration.
2. Read exactly one rules file: `references/TYPE.md` (`workspace` uses `book.md`).
3. Write the content only to `body.tex`: no preamble, no `\begin{document}`, no `\maketitle`.
   - `book-xe` and `workspace`: one file per chapter, each starting with `\chapter{...}`.
   - `article`, `homework`: sources go in a `thebibliography` block at the end of the content. `book`: sources go in `refs.bib`.
   - `beamer`: frames only; the title and outline frames are already there.
4. Run the script from this skill's folder:

```
python3 scripts/new.py article-pdf-vi OUT --title "..." --author "..." --body body.tex
```

   Options: `--subtitle`, `--institution`, `--macros macros.tex` (`\newcommand` lines), `--bib refs.bib`, `--set NAME=VALUE`, and `--body` again for each extra chapter. Homework: `--title` is the course; also `--set StudentID=...` and `--set Week=...`. Pass only values the user gave; ask for or leave the rest as placeholders.
5. If a TeX engine is installed, run the compile command that the script prints and fix errors. Otherwise say that it was not compiled.
6. Give the user the files. Do not paste the preamble into the chat.

If scripts cannot run here, copy the files of `assets/ID/` exactly and put the content in place.

## Existing document

Read the matching rules file and edit only what was asked. Add macros only in the `Custom names` block. Never replace the user's preamble unless asked.

## Read only when needed

- `references/macros.md`: standard macro definitions.
- `references/slidev.md`: writing Beamer for Slidev, or converting it.
- `references/full.md`: every rule with examples (long). Only for `review`.

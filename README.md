# LaTeX Style Guide & Templates

A single-page reference for LaTeX writing rules, with a macro pack and ready-to-compile document templates.

- **Rules** in groups, each with a Required / Recommended / Optional level, a document mode, and an aligned Don't / Do source comparison plus a rendered KaTeX preview where it helps.
- **Macro Pack**: five groups of definitions (`\R`, `\abs`, `\E`, `\dd`, …) with rendered previews and the full `mymath.sty` to copy or download.
- **Templates**: Article, Book/Report, Beamer and Homework × pdfLaTeX / XeLaTeX × Vietnamese / English, plus a custom Book/Report setup and a three-file Vietnamese exam template. Every template has a **file tree** next to the source (VS Code / Overleaf style: collapsible folders, file icons, line counts, keyboard navigation with the arrow keys, a note for the selected file and a Copy tree button). Each file is shown in a source pane with its own copy and download, and `Download .zip` fetches the whole template as a single archive (plus the sample `refs.bib` for Book/Report only: Article, Homework and Beamer keep the bibliography inside `main.tex` in a `thebibliography` block).
- **Notes workspace** (Type Workspace, XeLaTeX · Vietnamese, fixed): a multi-document repo layout with `.vscode/settings.json`, `.gitignore`, `shared/preamble.tex`, `shared/fonts.tex`, `shared/macros.tex`, and one root file plus one folder per document (`my-notes.tex`, `my-notes/chapter1.tex`, `my-notes/refs.bib`). Every chapter starts with `% !TEX root = ../my-notes.tex` so VS Code builds the root file. The `.zip` contains the whole tree.
- **Minimal switch** (Templates filter bar, off by default, remembered): swaps the custom Book/Report (XeLaTeX · Vietnamese) for a version with functional packages only. It is dimmed for Article, Beamer, Homework and Exam; Article is always the lean version.
- **Review**: a pitfalls table and a submission checklist that remembers what you ticked.
- **How to use**: the first page for new visitors (quick start, how to read the rules, what each template contains, how to use the rules with an AI assistant, VS Code workflow, keyboard shortcuts).
- **AI prompt**: a segmented control with rule sets, each with its own copy and download: **Common** (9 lines for any template), **Article**, **Book/Report**, **Beamer → Slidev** (rules for writing Beamer that converts cleanly, plus instructions to convert it to [Slidev](https://sli.dev/) with a minimalist, animated design; buttons download `slidev-starter.zip` and `euler-katex.css`, both generated in the browser), **Full**, and **Macros** (the Macro Pack definitions to declare in the Custom names block, `latex-macros.md`) (every rule, convention, common mistake and the checklist, `latex-rules.md`).

- **latex skill**: `Download skill (.zip)` on the AI prompt page builds one package for Claude, Gemini and ChatGPT (also Claude Code and Gemini CLI: unzip into `.claude/skills/` or `.agents/skills/`). The assistant writes only the content; `scripts/new.py` copies the template, so the preamble costs no tokens and cannot drift. Commands: `/latex article vi <topic>`, `/latex book xe en <topic>`, `/latex fix`, `/latex review`, `/latex slidev`; `/latex` alone lists them (ChatGPT uses `@latex`).
- **Copy link for AI**: one line pointing an assistant with web access at `ai/<type>-<engine>-<language>.md`, which holds the rules and one template without its comments. `llms.txt` lists all the files.

## Use

Open `index.html` in a browser (internet needed for the CDN libraries). The site is published with **Cloudflare Pages** at <https://latex-n-stuffs.pages.dev/>.

`llms.txt`, `ai/*.md` and `skills/latex/` are generated from `index.html` and committed, so no build command is needed on Cloudflare. After editing `index.html` run `node tools/build-ai.js` and commit the result (`--check` tells whether they are up to date).

The page itself needs no build step and no `npm install`. Dark is the default theme; the toggle in the top bar switches to light and the choice is remembered.

## Navigation

The left rail is the index: resources at the top, then filters and the rule groups (or macro groups, templates, review sections) for the current view. Selecting an item changes the URL, so every view can be linked to and the browser Back button works.

The rail's right edge is a drag handle — grab it to widen or narrow the index between 216 px and 42% of the window (max 520 px); the reading pane takes whatever is left. The handle shows a grab pill and a hairline on hover, and a brass line with a live `px` readout while dragging. Double-click it to go back to the default width. The chosen width is saved and restored before first paint. Below 900 px the rail collapses to the slide-over drawer and the handle is hidden.

| Route | Opens |
|---|---|
| `#/rules/LAB` | rule group |
| `#/rules/THM-05` | one rule, scrolled into view |
| `#/macros/operators` | macro group |
| `#/templates/book-xe-vi` | template |
| `#/templates/book-xe-vi/setup.tex` | template file |
| `#/review/pitfalls`, `#/review/checklist` | review section |
| `#/ai` | Markdown export |
| `#LAB-01` | old-style link, redirected to `#/rules/LAB-01` |

## Keyboard

| Key | Action |
|---|---|
| `Ctrl/⌘ K` or `/` | focus search |
| `↑` `↓` `⏎` | move through search results, open |
| `Esc` | close search, clear it, close the rail |
| `←` `→` | move within a focused filter (Type / Engine / Language) |
| `←` `→` | resize the index (focus the handle first); `Shift` for larger steps, `Home` / `End` for min / max |
| `j` / `k` | next / previous rule in the current group |
| `t` | switch theme |

## Edit

Everything lives in `index.html`:

| To change | Edit |
|---|---|
| Rules | `const RULES` — `[id, level, mode, title, explanation, don't, do, KaTeX preview]` |
| Rule groups | `const GR`, and `MD` / `LV` for mode and level labels |
| Pitfalls and checklist | `const DD`, `const CK` |
| Macros | `const MACROS`, `const KM` (preview macros), `const STY` (the generated `.sty`) |
| Template generator | `buildArticle()` (minimal Article, full environment names), `build()`, `thms()`, `body()`, `listcfg()`; extra Article environments come from `genExtra()` in the Macro Pack |
| Custom templates | `CUSTOM_WS` (the Workspace files), `bookMain()`, `bookSetup()`, `bookEn()` (turns the Vietnamese Book files into the English ones), `bookMainMin()`, `bookSetupMin()`, `CUSTOM_BOOK_MIN` (swapped in by `applyMin()`), `EX_MAIN` / `EX_SETUP` / `EX_HEADER`, `CUSTOM_BOOK`, `CUSTOM_EXAM` |
| AI Markdown export | `guide()` (Full), `G_BODY` / `G_ART` / `G_BOOK` with `guideCommon()`, `guideArticle()`, `guideBook()` (short sets) |
| AI files and skill | `aiPages()`, `skillFiles()`, `SKILL_MD`, `SKILL_PY`; written to disk by `tools/build-ai.js` |
| Colours and spacing | the token block at the top of `<style>` — `:root` for light, `.dark` for dark |
| Type | `Inter` (UI), `Newsreader` (titles), `JetBrains Mono` (code, IDs) |

Adding a rule to `RULES` is enough — the rail counts, the group reading view, search, deep links and the Markdown export all pick it up. A new group needs an entry in `GR` and an id prefix.

## Notes

- The comparison panes and template source are read-only; nothing is executed or validated in the browser.
- Long LaTeX lines wrap inside their panes and the pitfall table shrinks to the viewport, so the page never scrolls sideways — the rail width and gutters scale with the window.
- The top bar cannot wrap, so the search field is its only flexible item (`flex:1 1 0`, `min-width:0`): it gives up width first and the brand, scope chip and theme switch stay on screen down to a 320 px window. Without that, the input's default 20-character width acts as a floor and pushes the theme switch past the right edge.
- The Template filters (Type, Engine, Language) have no "All" option: one value each selects exactly one template, the rail lists its files, and choosing Exam fixes pdfLaTeX and Vietnamese. They are segmented controls: one track with a sliding knob, radio semantics (`←` / `→`), and only the results below them re-render so the selection visibly moves. Below 900px the Type control scrolls sideways and keeps the selected option in view.
- The `.zip` download is built in the browser with a small stored-mode ZIP writer, so it works offline and needs no library.
- Motion (ambient drift, group transition, panel spotlight, theme reveal) is disabled under `prefers-reduced-motion` and the theme switch falls back to an instant swap where the View Transitions API is unavailable.
- Printing (`Print rules` in the Export menu, or the browser's own print) drops the rail, bar and actions and prints the rule sheet.

## Beamer and Slidev

The Beamer templates are written for conversion to [Slidev](https://sli.dev/).

- **SLD-01 to SLD-12** limit Beamer to a subset that maps one-to-one to Slidev Markdown (one idea per frame, `\pause` only, KaTeX-safe math, simple macros, PNG/SVG figures).
- **SLD-13 to SLD-16** are optional `%! key: value` comments that LaTeX ignores: `%! topic:` (algebra, analysis, geometry, probability, number-theory, applied), `%! layout:`, `%! reveal: lines`, `%! interactive:`.
- **SLX-01 to SLX-16** (group *Slidev design*) make the result minimalist, animated and mathematical: Mali text font, near-monochrome with one topic accent, one idea per slide, `statement` layout for main results, step-by-step formulas (`$$ {1|2|all}`), `fade` transitions, light motion, at most 3 interactive slides, libraries bundled with npm (never a CDN at runtime). The AI decides when to add interaction.
- The **Beamer → Slidev** prompt holds the mapping table, the directives, the topic table and the component API (section 3 *Slidev design*).
- **Starter kit**: `style.css` (Mali, JetBrains Mono, `--sd-accent`), `euler-katex.css` (Euler math font for KaTeX: letters and digits only, base64, offline; delete its `@import` line to go back to default KaTeX), `setup/katex.ts`, and the components `Theorem`, `Block`, `Plot` (function-plot with sliders) and `Geo` (JSXGraph, draggable points). Run `npm install && npm run dev`.
- The Euler subset is derived from Neo Euler (Khaled Hosny, SIL OFL 1.1); the licence is in `fonts-LICENSE-OFL.txt` inside the zip.

The starter was verified with Slidev 52: the deck builds, no request leaves the machine, the Euler font is applied, sliders redraw the plot and vertices can be dragged.

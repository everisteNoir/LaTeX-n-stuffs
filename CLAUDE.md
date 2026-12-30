# LaTeX Style Guide & Templates

Single-page site (Cloudflare Pages, https://latex-n-stuffs.pages.dev/): `index.html` + `README.md`. The page needs no build; the AI text files are generated and committed. English UI. Everything (rules, templates, AI prompts, Slidev starter data) lives inside `index.html`.

## Files
- `index.html`: the whole site. `README.md`: user docs (keep in sync).
- `slidev-starter/`: editable source of the Slidev starter kit. `slidev-starter.zip` and `euler-katex.css` are built in the browser; never commit zip files.
- IMPORTANT: the starter files are also embedded in `index.html` as `const SLIDEV_STARTER={...}` (used by the "Download slidev-starter.zip / euler-katex.css" buttons). After changing anything in `slidev-starter/`, regenerate that object, or the site and the folder drift apart.

- `llms.txt`, `ai/*.md`, `skills/latex-style/`: GENERATED from the data script of `index.html` (the `<script>` containing `const TPL=[]`, which must stay DOM-free) by `aiPages()` / `skillFiles()`. Never edit them by hand. After any change to rules or templates run `node tools/build-ai.js` and commit the result; `--check` verifies.
- The AI prompt texts (`aiText()`) hold rules only, never templates. Finished files come from the skill or from Copy link for AI.
- After changing a template, compile it (pdflatex/xelatex) and check the log for `Missing character`.

## Structure of index.html (JS arrays/functions)
- `RULES`: `[id, level R|Y|G, mode art|book|bm|all, title, explanation, dont, do, katexPreview]`; groups in `GR` (prefix = group key, e.g. SLD, SLX), `MD` mode labels, `LV` levels (only R/Y/G exist).
- `DD` pitfalls, `CK` checklist, `MACROS`/`KM`/`STY`, `TPL` templates, `HOWTO`, `INDEX` (search), `AI_OPTS/AI_FILE/AI_HINT/aiText()` (AI prompts: Common, Article, Book/Report, Beamer to Slidev = `G_BM`, Full, Macros).
- Explorer/zip: `downloadTemplateZip`, `zipBlob` (stored-mode zip writer), `crc32`.
- Adding a rule to `RULES` is enough: counts, search, links and the Full export update by themselves.

## Gotchas
- A literal `</script>` inside any JS string/template ends the script block. Write `<\/script>` or avoid it (this broke the page twice).
- Rule examples use `r\`...\`` (String.raw): no backticks and no `${` inside.
- Single quotes inside the single-quoted HOWTO strings must be escaped or use `&quot;`.
- Level `O` does not exist; use R, Y or G.
- After editing, check every inline script parses (extract `<script>` blocks and run `new Function(code)`), then open the page and watch the console. `tailwind is not defined` is harmless offline.
- CDNs (KaTeX, fonts, tabler icons) need internet.

## Rule sets
~129 rules. Beamer to Slidev: SLD-01..16 (SLD-13..16 are `%!` directive comments), design group SLX-01..16. Slidev starter verified with Slidev 52 (builds, offline, Euler font, Plot sliders, Geo dragging).

## Working preferences
- Plan first, wait for the user's "OK", then code.
- Web UI fully English. Keep user-authored labels/author/institution text in their documents.
- Never use `hidelinks`. Article templates stay minimal.
- Slidev design decisions: Mali font, Euler math font on by default (one-line removal), light mode default, one accent per topic, external libs allowed (function-plot, jsxgraph; three.js only if useful), no `prefers-reduced-motion` rule.
- Slidev facts: slides need a blank line before and after `---`; blank lines inside `<v-click>`, `<Theorem>` etc.; `$$ {1|2|all}` reveals rows.

## Related (separate) project
`akmathsnotes-tex` (user's converted notes repo: Functional analysis, Galois) is not part of this folder.

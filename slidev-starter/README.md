# Slidev starter

Minimal, animated, mathematical slides: Mali + near-monochrome + one topic accent, KaTeX with the optional Euler math font, and two interactive components.

```
npm install
npm run dev        # http://localhost:3030
npm run build      # static site in dist/
npm run export     # PDF (needs: npm i -D playwright-chromium)
```

| File | Purpose |
|---|---|
| `slides.md` | the deck (headmatter + slides separated by `---` with a blank line before and after) |
| `style.css` | fonts, colours, `--sd-accent` (topic colour) |
| `euler-katex.css` | Euler math font (letters and digits only, base64, offline). Delete its `@import` line in `style.css` for the default KaTeX look |
| `setup/katex.ts` | KaTeX macros (`\R`, `\abs`, `\norm`, `\E`, `\dd`, ...) |
| `components/Theorem.vue` | `<Theorem type="definition" title="...">` |
| `components/Block.vue` | `<Block kind="alert" title="...">` |
| `components/Plot.vue` | `<Plot fn="a*sin(b*x)" :params="{a:[0,3,1]}" />` (function-plot, sliders) |
| `components/Geo.vue` | `<Geo :points="[[-3,-1],[3,-1],[0,3]]" :shapes="['polygon','circumcircle']" />` (JSXGraph, draggable) |

Topic colours for `--sd-accent`: algebra `#8C2F39`, analysis `#1F3A93`, geometry `#1F6F6B`, probability `#B7791F`, number theory `#6B3E7C`, applied `#3F5B73`.

Fonts: Mali (SIL OFL), JetBrains Mono (SIL OFL), Neo Euler subset (SIL OFL 1.1, see `fonts-LICENSE-OFL.txt`).
Docs: https://sli.dev

# Beamer → Slidev
Two jobs: (1) write Beamer so that it converts cleanly, (2) convert it to Slidev (https://sli.dev). Slidev reads Markdown (slides separated by ---) and renders formulas with KaTeX.

## 1. Writing Beamer (rules SLD-01 to SLD-16)
1. One idea per frame, with a title; about 6 bullets or 2 display formulas at most. No allowframebreaks (except on the references frame).
2. Overlays: only \pause and itemize/enumerate with [<+->]. Never \only, \uncover, \onslide, \alt, \visible.
3. Math: only commands KaTeX supports. Several lines: $$ with aligned inside (never align or equation). No \label, \eqref, \tag, \DeclareMathOperator, tikz-cd; write \operatorname{lcm}.
4. Macros: only \newcommand{\R}{\mathbb{R}} or with #1. No conditionals, packages, \def, \renewcommand.
5. Figures: PNG or SVG files in figures/, via \includegraphics. No TikZ inside a frame.
6. Theorems: theorem, lemma, proposition, corollary, definition, example, remark; unnumbered; result name in [...]; no labels.
7. Text styling: only \textbf, \emph, \alert, \texttt. No \color, \textcolor, font sizes, \vspace, \hspace, \hfill, \\.
8. Lists: itemize and enumerate, default markers, at most two levels, no custom labels such as (i) or (a).
9. Columns: at most two. Tables small, no \multirow or \multicolumn.
10. References: no \cite; cite in words, and end with a plain frame using itemize.
11. Speaker notes: \note{...}.
12. Default theme: no \setbeamercolor, \setbeamerfont, custom \usetheme.
13. Optional directives as comments: %! topic:, %! layout:, %! reveal: lines, %! interactive: (rules SLD-13 to SLD-16; see section 3). They never change how the Beamer compiles.
The common rules for symbols still apply (\le, \implies, \lvert x\rvert, \|x\|, \gcd, ...); KaTeX understands them all.

## 2. Converting a .tex file to Slidev
Output: slides.md; setup/katex.ts only if the source has macros (append them to the starter kit file). The components Theorem, Block, Plot and Geo come from the starter kit (section 3). Convert every frame, one slide each. If something is not in the table below, do not guess: list it under "Needs attention" at the end of your answer, with the line number.

| Beamer | Slidev |
|---|---|
| \title \author \institute \date + \titlepage | first slide: headmatter plus layout: cover (use the date as plain text) |
| \section{X} | slide with layout: section and # X |
| \begin{frame}{T} ... \end{frame} (also \frametitle) | one slide, starting with # T |
| itemize / enumerate | - item / 1. item |
| \pause between blocks | wrap each block that appears later in <v-click> ... </v-click> |
| itemize or enumerate with [<+->] | wrap the list in <v-clicks> ... </v-clicks> |
| block / alertblock / exampleblock | <Block title="T" kind="block, alert or example"> |
| theorem, lemma, proposition, corollary, definition, example, remark | <Theorem type="theorem" title="Name"> (type is the environment name) |
| columns (two) | layout: two-cols, left content, then ::right::, then right content |
| \includegraphics{figures/x.png} | ![](./figures/x.png) |
| tabular (small) | Markdown table |
| lstlisting / verbatim | fenced code block with the language name |
| $...$ and $$...$$ | unchanged |
| \textbf \emph \alert \texttt | ** ** , * * , <span class="text-red-500"> </span> , ` ` |
| \note{...} | <!-- ... --> as the last comment of the slide |
| \newcommand{\R}{\mathbb{R}} | setup/katex.ts macro '\\R': '\\mathbb{R}' ; with an argument '\\abs': '\\lvert #1\\rvert' |
| references frame | normal slide with a list |
| %! layout: X | layout: X in the slide frontmatter (statement, fact, center, two-cols, section, image-right) |
| %! reveal: lines before a display formula | `$$ {1\|2\|3\|all}` with one row per source line |
| %! interactive: plot ... | <Plot .../> after the slide text (see section 3) |
| %! interactive: geo ... | <Geo .../> after the slide text (see section 3) |

A simple block diagram that the source only describes may become a ```mermaid code block. Anything else drawn (TikZ, PNG placeholders) stays an image reference.

Rules for the output:
- Slides are separated by a line containing only ---, with a blank line before it and a blank line after it. A slide that needs a layout starts with a frontmatter block instead: ---, then key: value lines, then ---, then a blank line. Without the blank lines Slidev swallows slides.
- Put a blank line before and after Markdown inside <v-click>, <v-clicks>, <Theorem> and <Block>, otherwise Slidev does not render it as Markdown.
- Keep formulas as they are; do not rewrite them.
- Turn TeX typography into plain characters: -- becomes –, --- becomes —, ``text'' becomes “text”, and ~ becomes a normal space (also inside component titles).

Example. Beamer:
```latex
\begin{frame}{Cauchy--Schwarz}
  \begin{theorem}[Cauchy--Schwarz]
    $\lvert\langle x,y\rangle\rvert\le\|x\|\,\|y\|$.
  \end{theorem}
  \pause
  Equality holds iff $x,y$ are linearly dependent.
  \note{Mention the proof idea.}
\end{frame}
```
Slidev:
```md
---

# Cauchy–Schwarz

<Theorem type="theorem" title="Cauchy–Schwarz">

$\lvert\langle x,y\rangle\rvert\le\|x\|\,\|y\|$.

</Theorem>

<v-click>

Equality holds iff $x,y$ are linearly dependent.

</v-click>

<!--
Mention the proof idea.
-->
```

## 3. Slidev design: minimalist, animated, academic, mathematical
The goal is a beautiful deck, not a literal copy of the Beamer. Start from the Slidev starter kit (slidev-starter.zip, from the style-guide site). It already contains style.css (Mali font, colours), euler-katex.css (Euler math font), setup/katex.ts and the components Theorem, Block, Plot and Geo. Output only slides.md, plus extra macros appended to setup/katex.ts. Do not write CSS and do not restyle components.

Headmatter of the first slide: theme: default, colorSchema: light, aspectRatio: 16/9, transition: fade, title, and fonts with sans: Mali, mono: JetBrains Mono, provider: none.

### Directives (comments in the .tex, ignored by LaTeX)
- %! topic: algebra | analysis | geometry | probability | number-theory | applied (in the preamble). Missing: infer it from the content. Tell the user which accent to put in style.css (--sd-accent) in a line at the end of your answer.
- %! layout: statement | fact | center | two-cols | section | image-right (on the line before a frame). statement: one main result alone on the slide. fact: one number or short claim in large type.
- %! reveal: lines (on the line before a display formula): rows of aligned appear one by one.
- %! interactive: plot fn=a*sin(b*x) params=a:0..3:1,b:1..5:1 domain=-6.3..6.3 range=-3..3 caption="Drag the sliders" (before a frame): add a Plot component.
- %! interactive: geo points=-3,-1;3,-1;0,3 shapes=polygon,circumcircle,centroid caption="Drag the vertices A, B, C" : add a Geo component.
Without directives, decide yourself, always for the most beautiful and clearest result.

### Topics
| Topic | Accent | Typical effects and interactions |
|---|---|---|
| algebra | #8C2F39 | step reveal of derivations; \underbrace and \color to follow terms; v-switch for before/after |
| analysis | #1F3A93 | Plot with sliders (epsilon-delta, Taylor, convergence); step reveal of estimates |
| geometry | #1F6F6B | Geo with draggable points (centroid, circumcircle, loci); Plot for curves |
| probability | #B7791F | Plot of densities with parameter sliders; cases revealed one by one |
| number-theory | #6B3E7C | tables and congruence chains revealed by click; v-switch |
| applied | #3F5B73 | Plot of models with parameters; mermaid diagrams; code with magic-move |

### Design rules (SLX-01 to SLX-16 on the site)
1. Mali for text, JetBrains Mono for code, bundled with @fontsource; never a font from a CDN.
2. Near-monochrome plus one accent. Accent = definitions and main results; red #b4452f = warnings; grey = examples and notes. No other colours.
3. No decoration: no emoji, clip-art, gradients, shadows or background images.
4. One idea per slide, about 40 words at most. Split a crowded frame.
5. A main result goes alone on a slide with layout: statement (a single number: fact).
6. Theorem types: theorem, lemma, proposition = left bar; definition = outline; example, remark = grey.
7. Multi-row derivations: $$ {1|2|3|all} with one row of aligned per source line.
8. Emphasis inside a formula: \color{...}, \boxed, \underbrace, \cancel. v-mark is for words only, at most 2 per slide.
9. Transitions: fade; use slide-left only for a layout: section slide.
10. At most 5 clicks per slide, only for logical steps.
11. Motion: v-motion only to enter (12 px, 0.4 s). No looping or bouncing.
12. Before/after or changing code: <v-switch> or magic-move.
13. Interactive slides: at most 3 per talk, only when varying a parameter explains the idea. The initial state must already be a meaningful figure (PDF export shows it). End the slide with one line saying what to drag.
14. Libraries are bundled with npm (function-plot and jsxgraph are in the starter); never a CDN at runtime. Add three.js only for 3D content.
15. Euler math font is on by default; to go back to the default KaTeX font, delete the line @import './euler-katex.css'; in style.css.
16. Light mode is the default; dark only when asked.

### Components
- <Theorem type="theorem|lemma|proposition|definition|example|remark" title="Name"> ... </Theorem>
- <Block kind="alert|example|plain" title="T"> ... </Block>
- <Plot fn="a*sin(b*x)" :params="{a:[0,3,1], b:[1,5,1]}" :domain="[-6.3,6.3]" :range="[-3,3]" caption="..." /> (params: name:[min,max,initial])
- <Geo :points="[[-3,-1],[3,-1],[0,3]]" :shapes="['polygon','circumcircle','centroid']" caption="..." /> (shapes: polygon, circumcircle, centroid, segments)

# LaTeX rules (common)
Use the provided template. Change its preamble only by adding lines to the block % --- Custom names (add \newcommand lines here only) ---; write the rest between \begin{document} and \end{document}. If no template is provided, or it breaks these rules, rewrite the whole preamble.

1. Inline math: $...$. Display math: $$ on its own lines, formula indented 2 spaces, no blank line around or inside. Never \( \) or \[ \].
2. Number only equations that are cited: \begin{equation}\label{...} or align. Uncited equations use $$ (or equation*/align*) with no label. \begin and \end each on their own line.
3. Text: one paragraph on one line. A new paragraph is one blank line, used sparingly.
4. Never break a line mid-sentence or around inline math.
5. Anything numbered uses enumerate (labels (a), or (i) inside theorem-like environments, set automatically). Bullets use itemize. If a list opens a proof, a theorem-like environment or sol with no lead-in sentence, write \mbox{ } (with the space) after \begin{...}, then a blank line (keep it), then the list. Write the directions of an if-and-only-if proof as plain paragraphs starting with ($\implies$) and ($\impliedby$), never as a list.
6. Reference equations with \eqref (two: "\eqref{a} and \eqref{b}"; more than two: separated by commas, or \cref{a,b,c}). Use \cref / \Cref for an equation only when the word "Equation" must appear, e.g. at the start of a sentence. Reference everything else with \cref / \Cref, never "Theorem~\ref". Put \label only on things that are cited.
7. If an insertion or deletion changes printed numbers, rename every affected \label and update every \cref / \Cref / \eqref that points to it. Labels by name never change.
8. Notation: \sin and \operatorname{rank}; \,\mathrm{d}x; \lvert x\rvert, \|v\|; \langle x,y\rangle; \dots; \text{...} for words in formulas; \le and \ge (never \leq, \geq); \implies, \impliedby, \iff (never \Rightarrow, \Leftarrow, \Leftrightarrow); \gcd(a,b) and \lcm(a,b) (with \DeclareMathOperator{\lcm}{lcm}), never (a,b) or [a,b] for them (an open interval or ordered pair stays (a,b) if announced first); \mid in sets, \colon in maps; \left\right for stretchy brackets. Never | or || (and never \Vert, \lVert, \rVert) for absolute values and norms.
9. A symbol or unfamiliar name (PSL, Hom, ...) used 2+ times is declared once in the Custom names block with \newcommand (or \DeclareMathOperator when it takes an argument); never \def, never redefine an existing command. Templates have no macros: never use an undeclared macro such as \R, \abs or \E.

## Beamer
- Use the environments that Beamer already has: theorem, lemma, corollary, definition, example, proof, plus proposition and remark from the template.
- One idea per frame; reveal with \pause only; no \only, \onslide or custom overlays.
- Figures are PNG or SVG files. References are a plain itemize frame at the end, without \cite.

## Template: Beamer · XeLaTeX · VI
Return the finished document as complete files that compile. Copy the preamble below exactly; replace the placeholders and add the content.

### main.tex
```latex
%! topic: analysis
\documentclass[aspectratio=169]{beamer}

\usepackage{fontspec}
\IfFontExistsTF{Times New Roman}{\setmainfont{Times New Roman}}{\setmainfont{TeX Gyre Termes}}
\usepackage[vietnamese]{babel}

\usepackage{amsmath,amssymb}

\usetheme{default}
\setbeamertemplate{navigation symbols}{}

\deftranslation{Theorem}{Định lý}
\deftranslation{Lemma}{Bổ đề}
\deftranslation{Corollary}{Hệ quả}
\deftranslation{Definition}{Định nghĩa}
\deftranslation{Example}{Ví dụ}
\deftranslation{Proof}{Chứng minh}
\newtheorem{proposition}{Mệnh đề}
\newtheorem{remark}{Nhận xét}

% --- Custom names (add \newcommand lines here only; simple macros only, see SLD-04) ---

\title{Tiêu đề bài trình bày}
\author{Tác giả}
\institute{Đơn vị}
\date{\today}

\begin{document}
\begin{frame}\titlepage\end{frame}

\begin{frame}{Nội dung}
  \tableofcontents
\end{frame}

\begin{frame}{Tài liệu tham khảo}
  \begin{itemize}
    \item Tác giả, \emph{Tên sách}, năm.
  \end{itemize}
\end{frame}
\end{document}
```

# LaTeX rules (Book/Report)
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

## Book/Report
10. Environments (short names, one shared counter): thm, lem, prop, cor, defi, rem, ex, proof. Add no other environments unless asked.
11. proof sits directly under its statement (no blank line). Every other block is separated by exactly one blank line.
12. Labels: \label{chap1}, \label{sec2.1}, \label{subsec2.1.1}. Environments and equations: <prefix>_C<chapter>:<rest of printed number> with prefixes thm lem prop cor defi rem ex eq. Proposition 3.6.1 -> prop_C3:6.1; equation (3.6.2) -> eq_C3:6.2. Figures and tables: fig_C3:4, tab_C3:4. Famous named theorems, lemmas, propositions and corollaries may be labelled by name instead: thm_pythagoras, lem_zorn, thm_cauchy-schwarz (lower case, ASCII, hyphens, once per document); equations are always numbered.
13. Bibliography: BibTeX with natbib[numbers] and ieeetr; entries live in refs.bib; cite with \cite.
14. Use \chapter, \section and \subsection. Load hyperref as \usepackage[unicode]{hyperref}, never with hidelinks.

## Template: Book/Report · XeLaTeX · VI · Minimal
Return the finished document as complete files that compile. Copy the preamble below exactly; replace the placeholders and add the content.

### main.tex
```latex
% !TEX program = xelatex
% !TEX bibProgram = bibtex
\documentclass[12pt,a4paper,notitlepage,openany]{book}
\input{setup}

\title{Tiêu đề tài liệu}
\author{Tên tác giả}
\date{\today}

\begin{document}
\maketitle
\tableofcontents

\input{chapter1}

\addcontentsline{toc}{chapter}{Tài liệu tham khảo}
\nocite{*}
\bibliography{refs}
\end{document}
```

### setup.tex
```latex
\usepackage{fontspec} % XeLaTeX: font Unicode, đủ dấu tiếng Việt
\usepackage[vietnamese]{babel}
\usepackage{amsmath, amsthm, amssymb, mathtools}
\usepackage{enumitem, etoolbox, float, indentfirst}
\usepackage[top=2cm, bottom=2cm, left=2cm, right=1.5cm]{geometry}

\usepackage{graphicx, caption, subcaption, multirow, tabularx, booktabs}

\usepackage{tikz, tkz-tab, tikz-cd}
\usetikzlibrary{calc, arrows.meta}

\usepackage{listings}
\lstset{basicstyle=\ttfamily\small, breaklines=true, showstringspaces=false}

\usepackage[numbers]{natbib}
\bibliographystyle{ieeetr}

\usepackage[unicode]{hyperref}

% --- Custom names (add \newcommand lines here only) ---

\usepackage[capitalize,nameinlink]{cleveref}

\theoremstyle{plain}
\newtheorem{thm}{Định lí}
\newtheorem{lem}[thm]{Bổ đề}
\newtheorem{prop}[thm]{Mệnh đề}
\newtheorem{cor}[thm]{Hệ quả}
\theoremstyle{definition}
\newtheorem{defi}[thm]{Định nghĩa}
\newtheorem{ex}[thm]{Ví dụ}
\theoremstyle{remark}
\newtheorem{rem}[thm]{Nhận xét}
\numberwithin{thm}{section}
\numberwithin{equation}{section}

\crefname{thm}{Định lí}{Định lí}\Crefname{thm}{Định lí}{Định lí}
\crefname{lem}{Bổ đề}{Bổ đề}\Crefname{lem}{Bổ đề}{Bổ đề}
\crefname{prop}{Mệnh đề}{Mệnh đề}\Crefname{prop}{Mệnh đề}{Mệnh đề}
\crefname{cor}{Hệ quả}{Hệ quả}\Crefname{cor}{Hệ quả}{Hệ quả}
\crefname{defi}{Định nghĩa}{Định nghĩa}\Crefname{defi}{Định nghĩa}{Định nghĩa}
\crefname{rem}{Nhận xét}{Nhận xét}\Crefname{rem}{Nhận xét}{Nhận xét}
\crefname{ex}{Ví dụ}{Ví dụ}\Crefname{ex}{Ví dụ}{Ví dụ}
\crefname{section}{Mục}{Mục}\Crefname{section}{Mục}{Mục}
\crefname{subsection}{Mục}{Mục}\Crefname{subsection}{Mục}{Mục}
\crefname{chapter}{Chương}{Chương}\Crefname{chapter}{Chương}{Chương}
\crefname{equation}{Công thức}{Công thức}\Crefname{equation}{Công thức}{Công thức}
\crefname{figure}{Hình}{Hình}\Crefname{figure}{Hình}{Hình}
\crefname{table}{Bảng}{Bảng}\Crefname{table}{Bảng}{Bảng}

\theoremstyle{plain}
\newtheorem{pty}[thm]{Tính chất}
\crefname{pty}{Tính chất}{Tính chất}\Crefname{pty}{Tính chất}{Tính chất}

\setlist[enumerate,1]{label=(\alph*)}
\setlist[enumerate,2]{label=(\roman*)}
\newcommand{\romanlists}[1]{\AtBeginEnvironment{#1}{\setlist[enumerate,1]{label=(\roman*)}\setlist[enumerate,2]{label=(\alph*)}}}
\forcsvlist{\romanlists}{thm,lem,prop,cor,defi,rem}
\romanlists{pty}
```

### chapter1.tex
```latex
% !TEX root = main.tex

\chapter{Chương đầu tiên}\label{chap1}
```

### refs.bib
```bibtex
@article{smith2020,
  author  = {Smith, John and Nguyen, An},
  title   = {An Example Article},
  journal = {Journal of Examples},
  year    = {2020},
  volume  = {1},
  pages   = {1--10}
}

@book{rudin1976,
  author    = {Rudin, Walter},
  title     = {Principles of Mathematical Analysis},
  publisher = {McGraw-Hill},
  year      = {1976},
  edition   = {3}
}
```

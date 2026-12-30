# LaTeX rules (Article)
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

## Article
10. Environments: only the full names theorem, lemma, proposition, corollary, definition, example, remark, proof. No abbreviations; add no other environments unless asked.
11. proof sits directly under its statement (no blank line). Every other block is separated by exactly one blank line.
12. Labels: \label{sec3}, \label{subsec3.2}. Environments and equations: <prefix>_sec<section>:<printed number> with prefixes thm lem prop cor defi rem ex eq. Proposition 3.6 -> prop_sec3:6; equation (3.2) -> eq_sec3:2. Famous named theorems, lemmas, propositions and corollaries may be labelled by name instead: thm_pythagoras, lem_zorn, thm_cauchy-schwarz (lower case, ASCII, hyphens, once per document); equations are always numbered.
13. Bibliography: thebibliography{99} at the end, before \end{document}, IEEE style, keys like smith2020, cite with \cite only (no \citep, \citet, natbib or refs.bib).
14. Use \section and \subsection only; no \chapter. Load hyperref as \usepackage{hyperref}, never with hidelinks.

## Template: Article · XeLaTeX · VI
Return the finished document as complete files that compile. Copy the preamble below exactly; replace the placeholders and add the content.

### main.tex
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{fontspec}
\IfFontExistsTF{Times New Roman}{\setmainfont{Times New Roman}}{\setmainfont{TeX Gyre Termes}}
\usepackage[vietnamese]{babel}
\usepackage{amsmath,amssymb,amsthm,enumitem,etoolbox}
\usepackage{hyperref}
\usepackage[capitalize,nameinlink]{cleveref} % last

\theoremstyle{plain}
\newtheorem{theorem}{Định lý}
\newtheorem{lemma}[theorem]{Bổ đề}
\newtheorem{proposition}[theorem]{Mệnh đề}
\newtheorem{corollary}[theorem]{Hệ quả}
\theoremstyle{definition}
\newtheorem{definition}[theorem]{Định nghĩa}
\newtheorem{example}[theorem]{Ví dụ}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Nhận xét}
\numberwithin{theorem}{section}
\numberwithin{equation}{section}
\crefname{theorem}{Định lý}{Định lý}\Crefname{theorem}{Định lý}{Định lý}
\crefname{lemma}{Bổ đề}{Bổ đề}\Crefname{lemma}{Bổ đề}{Bổ đề}
\crefname{proposition}{Mệnh đề}{Mệnh đề}\Crefname{proposition}{Mệnh đề}{Mệnh đề}
\crefname{corollary}{Hệ quả}{Hệ quả}\Crefname{corollary}{Hệ quả}{Hệ quả}
\crefname{definition}{Định nghĩa}{Định nghĩa}\Crefname{definition}{Định nghĩa}{Định nghĩa}
\crefname{example}{Ví dụ}{Ví dụ}\Crefname{example}{Ví dụ}{Ví dụ}
\crefname{remark}{Nhận xét}{Nhận xét}\Crefname{remark}{Nhận xét}{Nhận xét}
\crefname{section}{Mục}{Mục}\Crefname{section}{Mục}{Mục}
\crefname{subsection}{Mục}{Mục}\Crefname{subsection}{Mục}{Mục}
\crefname{equation}{Công thức}{Công thức}\Crefname{equation}{Công thức}{Công thức}
\crefname{figure}{Hình}{Hình}\Crefname{figure}{Hình}{Hình}
\crefname{table}{Bảng}{Bảng}\Crefname{table}{Bảng}{Bảng}

\setlist[enumerate,1]{label=(\alph*)}
\setlist[enumerate,2]{label=(\roman*)}
\newcommand{\romanlists}[1]{\AtBeginEnvironment{#1}{\setlist[enumerate,1]{label=(\roman*)}\setlist[enumerate,2]{label=(\alph*)}}}
\forcsvlist{\romanlists}{theorem,lemma,proposition,corollary,definition,remark}

% --- Custom names (add \newcommand lines here only) ---

\title{Tiêu đề}
\author{Tác giả}
\date{\today}

\begin{document}
\maketitle

\end{document}
```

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

## Homework
- Packages: \usepackage{hyperref} (never hidelinks); \usepackage[capitalize,nameinlink]{cleveref} loaded LAST. Bibliography: Article, Homework and Beamer have no natbib and no refs.bib; write a thebibliography block ({99}) at the end of the file in IEEE style, keys author+year (smith2020), cite with \cite, compile twice. Book/Report uses \usepackage[numbers]{natbib}, \bibliographystyle{ieeetr}, \bibliography{refs} and a refs.bib file next to main.tex (run bibtex).
- Book/Report, Homework, Beamer: short names with one shared counter: thm lem prop cor defi rem ex; extended (commented out by default): claim conj axiom asm fact nota prob exer ques; long names stay commented. Never name an environment def, not or note. Label prefixes: thm lem prop cor defi rem ex eq fig tab (+ the extended names).
- Homework: own counter for prob; theorems numbered within prob. Labels prob_hw:3, lem_prob2:1, eq_prob2:3. Solutions in the sol environment, toggled by \solutionstrue / \solutionsfalse.

## Template: Homework · XeLaTeX · EN
Return the finished document as complete files that compile. Copy the preamble below exactly; replace the placeholders and add the content.

### main.tex
```latex
\documentclass[12pt,a4paper]{article}

\usepackage{fontspec}
\setmainfont{Latin Modern Roman}
\usepackage[english]{babel}

\usepackage{amsmath,amssymb,mathtools,booktabs,graphicx}
\usepackage{amsthm,enumitem,etoolbox}
\usepackage{environ}
\usepackage{hyperref}
\usepackage[capitalize,nameinlink]{cleveref} % load LAST

\newtheorem{prob}{Problem}
\theoremstyle{plain}
\newtheorem{thm}{Theorem}[prob]
\newtheorem{lem}[thm]{Lemma}
\newtheorem{prop}[thm]{Proposition}
\newtheorem{cor}[thm]{Corollary}
\theoremstyle{definition}
\newtheorem{defi}[thm]{Definition}
\newtheorem{ex}[thm]{Example}
\theoremstyle{remark}
\newtheorem{rem}[thm]{Remark}
\numberwithin{equation}{prob}

\crefname{thm}{Theorem}{Theorems}\Crefname{thm}{Theorem}{Theorems}
\crefname{lem}{Lemma}{Lemmas}\Crefname{lem}{Lemma}{Lemmas}
\crefname{prop}{Proposition}{Propositions}\Crefname{prop}{Proposition}{Propositions}
\crefname{cor}{Corollary}{Corollaries}\Crefname{cor}{Corollary}{Corollaries}
\crefname{defi}{Definition}{Definitions}\Crefname{defi}{Definition}{Definitions}
\crefname{rem}{Remark}{Remarks}\Crefname{rem}{Remark}{Remarks}
\crefname{ex}{Example}{Examples}\Crefname{ex}{Example}{Examples}
\crefname{prob}{Problem}{Problems}\Crefname{prob}{Problem}{Problems}

\setlist[enumerate,1]{label=(\alph*)}
\setlist[enumerate,2]{label=(\roman*)}
\newcommand{\romanlists}[1]{\AtBeginEnvironment{#1}{\setlist[enumerate,1]{label=(\roman*)}\setlist[enumerate,2]{label=(\alph*)}}}
\forcsvlist{\romanlists}{thm,lem,prop,cor,defi,rem}

\newif\ifsolutions\solutionstrue % use \solutionsfalse to hide solutions
\NewEnviron{sol}{\ifsolutions\par\noindent\textit{Solution.}\ \BODY\par\fi}

% --- Custom names (add \newcommand lines here only) ---

\newcommand{\StudentName}{Full name}
\newcommand{\StudentID}{Student ID}
\newcommand{\Course}{Course name}
\newcommand{\Week}{1}

\title{\Course\\ \large Homework, week \Week}
\author{\StudentName\ (\StudentID)}
\date{\today}

\begin{document}
\maketitle

\begin{prob}
\end{prob}
\begin{sol}
\end{sol}

\end{document}
```

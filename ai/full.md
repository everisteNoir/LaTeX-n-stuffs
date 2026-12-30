# LaTeX style guide (rules for AI assistants)

Follow every rule below when writing or editing LaTeX. Treat Required rules as mandatory. If a user request conflicts with a rule, point it out and ask.

## Fixed conventions
- Packages: \usepackage{hyperref} (never hidelinks); \usepackage[capitalize,nameinlink]{cleveref} loaded LAST. Bibliography: Article, Homework and Beamer have no natbib and no refs.bib; write a thebibliography block ({99}) at the end of the file in IEEE style, keys author+year (smith2020), cite with \cite, compile twice. Book/Report uses \usepackage[numbers]{natbib}, \bibliographystyle{ieeetr}, \bibliography{refs} and a refs.bib file next to main.tex (run bibtex).
- Custom names: every template has an empty block % --- Custom names (add \newcommand lines here only) ---. Templates ship with no macros. A symbol or unfamiliar name (PSL, Hom, ...) used 2+ times is declared once there: \newcommand{\PSL}{\mathrm{PSL}}, or \DeclareMathOperator{\Hom}{Hom} for names taking an argument. Frequent symbols are declared exactly as in the Macro Pack. With a template that follows the rules, only add lines to that block; otherwise rewrite the whole preamble.
- Math: $...$ inline, $$...$$ display. Never \( \) or \[ \].
- Equations: cited => equation/align with \label. Not cited => equation*/align*/$$ (no label). Cite equations with \eqref (two: \eqref{a} and \eqref{b}; more than two: commas, or \cref{a,b,c}); use \cref/\Cref for an equation only when the word "Equation" must appear, e.g. at the start of a sentence.
- Article: only the full environment names theorem lemma proposition corollary definition example remark proof (shared counter); no abbreviations and no extra environments unless asked. Label prefixes: thm lem prop cor defi rem ex eq.
- Book/Report, Homework, Beamer: short names with one shared counter: thm lem prop cor defi rem ex; extended (commented out by default): claim conj axiom asm fact nota prob exer ques; long names stay commented. Never name an environment def, not or note. Label prefixes: thm lem prop cor defi rem ex eq fig tab (+ the extended names).
- Article labels: sec7, subsec7.2, <prefix>_sec<section>:<printed number> (prop_sec3:6), eq_sec3:2.
- Book/Report labels: chap1, sec2.1, subsec2.1.1, <prefix>_C<chapter>:<rest of printed number> (prop_C3:6.1), eq_C3:6.2, fig_C3:4, tab_C3:4. Use \numberwithin{thm}{section}.
- Homework: own counter for prob; theorems numbered within prob. Labels prob_hw:3, lem_prob2:1, eq_prob2:3. Solutions in the sol environment, toggled by \solutionstrue / \solutionsfalse.
- Labels by name: a famous theorem, lemma, proposition or corollary with a standard name may use <prefix>_<name> (thm_pythagoras, lem_zorn, thm_cauchy-schwarz): lower case, ASCII, hyphens, once per document. Equations, definitions, examples and remarks stay numbered.
- If an insertion or deletion changes printed numbers, rename every affected \label and update every \cref / \Cref / \eqref that points to it. Labels by name never change.
- Vietnamese: pdfLaTeX = [T5]{fontenc} + [utf8]{inputenc} + babel[vietnamese]; XeLaTeX = fontspec + babel[vietnamese]. Localise every \crefname and \Crefname with capitalised names (Vietnamese templates).
- Tables use booktabs; caption above tables, below figures.
- Text layout: one paragraph = one line; a new paragraph = two Enters, used sparingly; never break lines mid-sentence or around inline math.
- Display math: $$ opens and closes on their own lines, formula indented two spaces, no blank line around or inside. Same for equation(*) and align(*): \begin and \end on their own lines.
- Theorems: proof directly under its statement (no blank line); one blank line between all other blocks.
- Lists: anything numbered uses enumerate (never typed by hand); bullets use itemize. Labels (a),(b) by default, (i),(ii) inside theorem-like environments; nested: outer (a), inner (i). Load enumitem and etoolbox. If a list opens a proof, a theorem-like environment or sol with no lead-in sentence, write \mbox{ } (with the space) after \begin{...}, then a blank line (keep it), then the list. Write the directions of an if-and-only-if proof as paragraphs starting with ($\implies$) and ($\impliedby$), not as a list.
- Symbols: \le and \ge (never \leq, \geq; \leqslant, \geqslant, \nleq, \ngeq are allowed). Absolute values: \lvert x\rvert. Norms: \|v\| (never |, ||, \Vert, \lVert, \rVert). Greatest common divisor \gcd(a,b) and least common multiple \lcm(a,b), never (a,b) or [a,b] for them; an open interval or an ordered pair stays (a,b) when announced first ("the interval (a,b)"). Logic arrows: \implies, \impliedby, \iff (never \Rightarrow, \Leftarrow, \Leftrightarrow) except where space is tight.

## Rules
- LAB-01 [Required; Article] Article labels: Section: sec<N>. Subsection: subsec<N.M>. Environments: <env>_sec<section>:<printed number>. Equations: eq_sec<section>:<number>.
  DONT: \label{section-7} ⏎ \label{thm:main}
  DO: \label{sec7} ⏎ \label{subsec7.2} ⏎ \label{prop_sec3:6}  % Proposition 3.6 ⏎ \label{eq_sec3:2}    % equation (3.2)
- LAB-02 [Required; Book/Report] Book/Report labels: Chapter: chap<N>. Section: sec<N.M>. Subsection: subsec<N.M.K>. Environments: <env>_C<chapter>:<rest of printed number>.
  DONT: \label{ch3} ⏎ \label{prop3.6.1}
  DO: \label{chap1} ⏎ \label{sec2.1} ⏎ \label{subsec2.1.1} ⏎ \label{prop_C3:6.1}  % Proposition 3.6.1 ⏎ \label{eq_C3:6.2}    % equation (3.6.2)
- LAB-03 [Required; Common] Label prefixes: Prefix equals the short environment name in every template: thm lem prop cor defi rem ex eq (Book/Report also fig, tab). Extended (not in Article): claim conj axiom asm fact nota prob exer ques.
  DONT: \label{theorem_main} ⏎ \label{def_sec3:2}
  DO: \label{thm_sec3:6} ⏎ \label{defi_sec3:2}
- LAB-04 [Required; Book/Report] Figures and tables per chapter: In Book/Report, figures and tables are numbered by chapter.
  DONT: \label{fig:plot}
  DO: \label{fig_C3:4} ⏎ \label{tab_C3:4}
- LAB-05 [Required; Common] Label only what is cited: No citation, no \label. Unlabelled equations use equation* or align*.
  DONT: \begin{equation}\label{eq_sec1:1} ⏎   a=b ⏎ \end{equation}  % never cited
  DO: \begin{equation*} ⏎   a=b ⏎ \end{equation*}
- LAB-06 [Required; Common] Use \cref: Never type the name by hand. Equations follow EQ-06 (\eqref).
  DONT: Theorem~\ref{thm_sec3:6}
  DO: \cref{thm_sec3:6}   % mid-sentence ⏎ \Cref{thm_sec3:6}   % sentence start
- LAB-08 [Required; Common] Homework labels: Problem counter is "prob"; theorems are numbered per problem.
  DONT: \label{lem1}
  DO: \label{prob_hw:3} ⏎ \label{lem_prob2:1} ⏎ \label{eq_prob2:3}
- LAB-10 [Required; Common] Labels by name for famous results: A famous theorem, lemma, proposition or corollary with a standard name may be labelled by name: <prefix>_<name>, lower case, ASCII, English, words joined by hyphens. Equations, definitions, examples and remarks always use the numbered form. Each name is used once per document (variants: thm_hahn-banach-weak). Name labels never change when numbers shift (LAB-09).
  DONT: \begin{theorem}[Pythagoras]\label{thm_sec3:6}   % famous: use the name ⏎ \label{thm_main-result}                         % not a famous name: use the number
  DO: \begin{theorem}[Pythagoras]\label{thm_pythagoras} ⏎ \begin{lemma}[Zorn]\label{lem_zorn} ⏎ \begin{theorem}[Cauchy--Schwarz]\label{thm_cauchy-schwarz} ⏎ \begin{proposition}\label{prop_sec3:6}   % result of this document: number
- LAB-07 [Recommended; Common] Label placement: Put \label right after \begin{env}; for figures and tables, after \caption.
  DONT: \begin{figure} ⏎   \label{fig_C3:4} ⏎   \caption{Plot}
  DO: \begin{figure} ⏎   \caption{Plot} ⏎   \label{fig_C3:4}
- LAB-09 [Required; Common] Renumbering updates labels: When an insertion or deletion changes printed numbers, rename every affected \label and update every \cref / \Cref / \eqref that points to it. Labels by name (LAB-10) are exempt.
  DONT: % a lemma was inserted before Proposition 3.6 (now 3.7) ⏎ \label{prop_sec3:6}   % stale
  DO: \label{prop_sec3:7}     % renamed ⏎ % and every \cref{prop_sec3:6} changed to \cref{prop_sec3:7}
- PRE-01 [Required; Common] cleveref loads last: Load after hyperref and amsthm.
  DONT: \usepackage{cleveref} ⏎ \usepackage{hyperref}
  DO: \usepackage{hyperref} ⏎ \usepackage[capitalize,nameinlink]{cleveref}
- PRE-02 [Required; Common] Bibliography setup: Article, Homework and Beamer: no natbib and no refs.bib; write a thebibliography block inside the file (see BIB-01). Book/Report: natbib with numbers and the ieeetr style.
  DONT: \usepackage{biblatex}   % or natbib in an Article
  DO: % Book/Report only ⏎ \usepackage[numbers]{natbib} ⏎ \bibliographystyle{ieeetr} ⏎ \bibliography{refs}
- PRE-03 [Required; Common] Load order: Engine/fonts, then math, then hyperref, then cleveref.
  DONT: \usepackage{cleveref} ⏎ \usepackage{amsmath}
  DO: \usepackage{amsmath,amssymb,amsthm,mathtools} ⏎ \usepackage{hyperref} ⏎ \usepackage[capitalize,nameinlink]{cleveref}
- PRE-09 [Required; Common] hyperref without hidelinks: Load hyperref plainly (Book/Report: [unicode]); never with hidelinks.
  DONT: \usepackage[hidelinks]{hyperref}
  DO: \usepackage{hyperref}
- PRE-04 [Recommended; Common] Choose one engine: pdfLaTeX: fontenc + inputenc. XeLaTeX/LuaLaTeX: fontspec. Never mix them.
  DONT: \usepackage{fontspec} ⏎ \usepackage[T1]{fontenc}
  DO: % pdfLaTeX ⏎ \usepackage[T1]{fontenc} ⏎ \usepackage[utf8]{inputenc} ⏎ % XeLaTeX ⏎ \usepackage{fontspec}
- PRE-06 [Recommended; Common] Trailing % in macros: Stop stray spaces inside macro definitions.
  DONT: \newcommand{\hi}{ ⏎   Hello ⏎ }
  DO: \newcommand{\hi}{% ⏎   Hello% ⏎ }
- PRE-08 [Required; Book/Report] refs.bib for Book/Report: Book/Report: natbib + \bibliography{refs} needs refs.bib next to main.tex; run bibtex between LaTeX runs. Article, Homework and Beamer do not use refs.bib.
  DONT: \bibliography{refs}   % but no refs.bib file
  DO: % refs.bib ⏎ @article{smith2020, ⏎   author  = {Smith, John}, ⏎   title   = {An Example}, ⏎   journal = {Journal of Examples}, ⏎   year    = {2020} ⏎ }
- BIB-01 [Required; Article] Bibliography inside the file: Article, Homework and Beamer: no refs.bib, no natbib. Put a thebibliography block at the end of the file, before \end{document}, and cite with \cite. Compile twice; no bibtex.
  DONT: \bibliographystyle{ieeetr} ⏎ \bibliography{refs}   % needs refs.bib
  DO: \begin{thebibliography}{99} ⏎   \bibitem{smith2020} ⏎     J. Smith and A. Nguyen, \textquotedblleft An example article,\textquotedblright\ \emph{Journal of Examples}, vol.~1, no.~2, pp.~1--10, 2020. ⏎ \end{thebibliography}
- BIB-02 [Recommended; Article] Citation keys: Keys are author plus year, lower case.
  DONT: \bibitem{ref1}  ...  \cite{ref1}
  DO: \bibitem{smith2020}  ...  \cite{smith2020}
- BIB-03 [Recommended; Article] IEEE style items: One \bibitem per source, written in IEEE style: initials first, title in quotes, journal in italics, volume, number, pages, year.
  DONT: \bibitem{a} Smith, J. (2020). An example. Journal of Examples, 1(2).
  DO: \bibitem{smith2020} ⏎   J. Smith, \textquotedblleft An example,\textquotedblright\ \emph{Journal of Examples}, vol.~1, no.~2, pp.~1--10, 2020.
- TXT-01 [Required; Common] No arbitrary line breaks: Write a paragraph as one line. A new indented paragraph is two Enters; use it only when the idea changes. Never break a line mid-sentence or around inline math. Applies to Article, Book/Report, Homework and Beamer. The blank line after \mbox{ } (LST-04) is an intended exception.
  DONT: Cho $abc$ ⏎ là ⏎ một hình tam giác
  DO: Cho $abc$ là một hình tam giác.
- TXT-02 [Required; Common] Display math on its own lines: $$ opens and closes on separate lines, the formula is indented two spaces, and there is no blank line around or inside. Text before and after stays in the same paragraph.
  DONT: Ta có $$ a=b, $$ trong đó $b>0$. ⏎  ⏎ Ta có ⏎  ⏎ $$ ⏎   a=b, ⏎ $$ ⏎  ⏎ trong đó $b>0$.
  DO: Ta có ⏎ $$ ⏎   a=b, ⏎ $$ ⏎ trong đó $b>0$.
- MATH-01 [Required; Common] Inline math: Use $...$, never \( \).
  DONT: \(x^2+1\)
  DO: $x^2+1$
- MATH-02 [Required; Common] Display math: Use $$...$$, never \[ \].
  DONT: \[ x^2+1 \]
  DO: $$ ⏎   x^2+1. ⏎ $$
- MATH-03 [Required; Common] No blank lines in display math: A blank line inside display math breaks compilation.
  DONT: $$ ⏎   a=b ⏎  ⏎   +c ⏎ $$
  DO: $$ ⏎   a=b+c ⏎ $$
- MATH-04 [Required; Common] No eqnarray: Use align (labelled) or align* (unlabelled).
  DONT: \begin{eqnarray} ⏎  a&=&b ⏎ \end{eqnarray}
  DO: \begin{align*} ⏎   a &= b \\ ⏎     &= c. ⏎ \end{align*}
- MATH-05 [Recommended; Common] gather, split, cases: Use cases for piecewise definitions, gather for centred lines, split for one equation across lines.
  DONT: \begin{array}{ll} x & x\ge0 \\ -x & x<0 \end{array}
  DO: \begin{cases} ⏎   x  & x\ge 0 \\ ⏎   -x & x<0 ⏎ \end{cases}
- EQ-01 [Required; Common] Numbering follows citation: Labelled: equation/align. Unlabelled: equation*/align* or $$.
  DONT: \begin{equation} ⏎   a=b ⏎ \end{equation}
  DO: \begin{equation}\label{eq_sec2:1} ⏎   a=b ⏎ \end{equation} ⏎ \begin{equation*} ⏎   a=b ⏎ \end{equation*}
- EQ-02 [Recommended; Common] Manual tags: Use \tag for hand-numbered formulas and cite them with \eqref or \cref.
  DONT: $$ a=b \quad (*) $$
  DO: $$ ⏎   a=b \tag{$*$} ⏎ $$
- EQ-03 [Recommended; Common] Punctuation in display math: Commas and full stops belong inside the formula.
  DONT: $$ ⏎   a=b ⏎ $$ ⏎ where $b>0$
  DO: $$ ⏎   a=b, ⏎ $$ ⏎ where $b>0$.
- EQ-04 [Recommended; Article] Number equations within sections: Counter restarts in each section: (3.1), (3.2).
  DONT: % equations numbered (27), (28), ...
  DO: \numberwithin{equation}{section}
- EQ-06 [Required; Common] Cite equations with \eqref: Cite equations with \eqref, which prints (3.2). Exception: use \cref / \Cref when the word "Equation" must appear, for example at the start of a sentence. Two equations: \eqref{a} and \eqref{b} (Vietnamese: và). More than two: separate with commas, or use \cref{a,b,c}.
  DONT: Theo \cref{eq_sec3:2}, ta có ... ⏎ Equation~\ref{eq_sec3:2} cho thấy ...
  DO: Theo \eqref{eq_sec3:2}, ta có ... ⏎ Từ \eqref{eq_sec3:1} và \eqref{eq_sec3:2} suy ra ... ⏎ Từ \eqref{eq_sec3:1}, \eqref{eq_sec3:2}, \eqref{eq_sec3:3} suy ra ... ⏎ Từ \cref{eq_sec3:1,eq_sec3:2,eq_sec3:3} suy ra ... ⏎ \Cref{eq_sec3:2} cho thấy ...   % exception: sentence starts with the word
- EQ-05 [Required; Common] Layout of equation and align: \begin and \end each on their own line, no blank line before or after the block.
  DONT: Ta có \begin{equation*} a=b \end{equation*} ⏎  ⏎ trong đó $b>0$.
  DO: Ta có ⏎ \begin{equation*} ⏎   a=b, ⏎ \end{equation*} ⏎ trong đó $b>0$.
- LST-04 [Required; Common] \mbox{ } before a list that opens an environment: When enumerate or itemize starts a proof, a theorem-like environment or sol with no lead-in sentence, write \mbox{ } (with the space) right after \begin{...}, then one blank line, then the list. That blank line is an intended exception to TXT-01. With a lead-in sentence no \mbox{ } is needed.
  DONT: \begin{proof} ⏎   \begin{enumerate} ⏎     \item ... ⏎   \end{enumerate} ⏎ \end{proof}
  DO: \begin{proof} \mbox{ } ⏎  ⏎   \begin{enumerate} ⏎     \item ... ⏎     \item ... ⏎   \end{enumerate} ⏎ \end{proof} ⏎  ⏎ \begin{theorem} ⏎   The following are equivalent: ⏎   \begin{enumerate} ⏎     \item ... ⏎   \end{enumerate} ⏎ \end{theorem}
- LST-05 [Required; Common] Two-direction proofs: Write each direction of an if-and-only-if proof as its own paragraph starting with ($\implies$) or ($\impliedby$). Do not use itemize or enumerate for them.
  DONT: \begin{proof} ⏎   \begin{itemize} ⏎     \item[($\implies$)] ... ⏎   \end{itemize} ⏎ \end{proof}
  DO: \begin{proof} ⏎   ($\implies$) Assume ... ⏎  ⏎   ($\impliedby$) Assume ... ⏎ \end{proof}
- LST-01 [Required; Common] Numbered things use enumerate: Anything with a count (steps, conditions, parts a, b, c) is an enumerate list; bullets use itemize. \begin, \end and every \item sit on their own lines.
  DONT: 1. Hàm $f$ liên tục. ⏎ 2. Hàm $f$ bị chặn. ⏎  ⏎ (a) $x>0$ \\ ⏎ (b) $y>0$
  DO: \begin{enumerate} ⏎   \item Hàm $f$ liên tục. ⏎   \item Hàm $f$ bị chặn. ⏎ \end{enumerate}
- LST-02 [Required; Common] (i) in theorems, (a) elsewhere: Inside thm lem prop cor defi rem the labels are (i), (ii); elsewhere (a), (b). Nested: outer (a), inner (i). The templates switch this automatically.
  DONT: \begin{thm} ⏎   \begin{enumerate}[label=(\alph*)] ⏎     \item ... ⏎   \end{enumerate} ⏎ \end{thm}
  DO: \begin{thm} ⏎   The following are equivalent: ⏎   \begin{enumerate} ⏎     \item ...   % printed (i) ⏎     \item ...   % printed (ii) ⏎   \end{enumerate} ⏎ \end{thm}
- LST-03 [Recommended; Common] Labels on items: \label right after \item, only when the item is cited (see LAB-05).
  DONT: \item ... \label{item1}  % never cited
  DO: \item\label{item_sec3:1} ...  % cited later with \cref
- SYM-01 [Required; Common] Upright operators: Named functions are upright; unfamiliar names follow MAC-06.
  DONT: $sin x$, $rank A$
  DO: $\sin x$, $\rank A$   % \DeclareMathOperator{\rank}{rank} once
- SYM-02 [Required; Common] Upright differential: Thin space before d, upright d.
  DONT: \int f(x)dx
  DO: \int f(x)\,\mathrm{d}x
- SYM-03 [Recommended; Common] Upright constants: e and i as constants are upright.
  DONT: e^{ix}
  DO: \mathrm{e}^{\mathrm{i}x}
- SYM-06 [Required; Common] Words use \text: Words inside formulas are text.
  DONT: x_{max}, if x>0
  DO: x_{\max},\quad \text{if } x>0
- SYM-09 [Recommended; Common] Logic arrows: Prefer \implies, \impliedby and \iff to \Rightarrow, \Leftarrow and \Leftrightarrow: they are longer and add spacing. Short arrows are fine only where space is tight (subscripts, tables, cases).
  DONT: $A \Rightarrow B$,  $A \Leftrightarrow B$,  $A \Leftarrow B$
  DO: $A \implies B$,  $A \iff B$,  $A \impliedby B$
- SYM-08 [Required; Common] \le and \ge: Use \le and \ge, never \leq or \geq. \leqslant, \geqslant, \nleq and \ngeq are allowed (no shorter form exists).
  DONT: $x \leq y$,  $a \geq 0$
  DO: $x \le y$,  $a \ge 0$
- SYM-04 [Recommended; Common] Alphabets: \mathbb for number sets, \mathcal for families, \mathfrak for algebras, \mathscr for sigma-algebras.
  DONT: R, F, g
  DO: \mathbb{R}, \mathcal{F}, \mathfrak{g}
- SYM-05 [Recommended; Common] Vectors and matrices: Pick one style (bold) and keep it in the whole document.
  DONT: \vec{x}, \mathbf{A}, \underline{y}
  DO: \boldsymbol{x}, \mathbf{A}
- SYM-07 [Optional; Common] Textual subscripts: Labels used as subscripts are upright text.
  DONT: x_{train}
  DO: x_{\text{train}}
- DEL-01 [Required; Common] Stretchy delimiters: \left\right for stretchy, \bigl\bigr for fixed size.
  DONT: (\frac{a}{b})
  DO: \left(\frac{a}{b}\right)
- DEL-02 [Required; Common] Absolute value and norm: Use \lvert \rvert for absolute values and \| for norms. Never | or ||, and never \Vert, \lVert or \rVert.
  DONT: |x|, ||v||, \Vert v\Vert, \lVert v\rVert
  DO: \lvert x\rvert,\ \|v\|
- DEL-03 [Required; Common] Angle brackets: Use \langle \rangle, not < >.
  DONT: <x,y>
  DO: \langle x,y\rangle
- DEL-04 [Recommended; Common] \mid and \colon: \mid in sets, \colon in maps.
  DONT: \{x | x>0\}, f: A\to B
  DO: \{x \mid x>0\},\ f\colon A\to B
- DEL-05 [Optional; Common] Paired delimiters: Declare once, get auto-sizing with the star form.
  DONT: \left\lvert \frac{a}{b} \right\rvert
  DO: \DeclarePairedDelimiter{\abs}{\lvert}{\rvert} ⏎ \abs*{\frac{a}{b}}
- SPC-03 [Required; Common] Dots: Use \dots, \cdots, \vdots, \ddots.
  DONT: 1,2,...,n
  DO: 1,2,\dots,n
- SPC-01 [Recommended; Common] Spaces: \, thin, \: medium, \; thick, \quad between conditions.
  DONT: x>0 ,y>0
  DO: x>0,\quad y>0
- SPC-02 [Recommended; Common] Negative space: Use \! only for tight integral signs, never in chains.
  DONT: x\!\!\!\!y
  DO: \int_0^1\!\!\int_0^1 f\,\mathrm{d}x\,\mathrm{d}y
- SPC-04 [Recommended; Common] Products: \cdot for multiplication, \times for sizes and cross products.
  DONT: a*b, 3 x 4
  DO: a\cdot b,\ 3\times 4
- SPC-05 [Recommended; Common] Minus signs: A minus in running text is still math.
  DONT: the value -1
  DO: the value $-1$
- SPC-06 [Optional; Common] Primes: Use ^{\prime} only for stacked cases; f' and f'' otherwise.
  DONT: f^{'}
  DO: f',\ f''
- FLD-07 [Required; Common] Greatest common divisor: Write the greatest common divisor as \gcd(a,b), also \gcd(a,b,c), never (a,b). An open interval or an ordered pair is still written (a,b), but say so first ("the interval (a,b)", "the ordered pair (a,b)") so the reader knows.
  DONT: $(a,b)=1$,  $d=(12,18)$
  DO: $\gcd(a,b)=1$,  $d=\gcd(12,18)$,  $\gcd(a,b,c)$ ⏎ % allowed when announced first: ⏎ Let $(a,b)$ be an open interval. ⏎ Let $(a,b)$ be an ordered pair.
- FLD-08 [Required; Common] Least common multiple: Write the least common multiple as \lcm(a,b), never [a,b]. Declare \DeclareMathOperator{\lcm}{lcm} once (MAC-06); if it is used only once, \operatorname{lcm}(a,b) is fine.
  DONT: $[a,b]=12$
  DO: $\lcm(a,b)=12$   % \DeclareMathOperator{\lcm}{lcm} ⏎ $\operatorname{lcm}(a,b)=12$   % used only once
- FLD-01 [Recommended; Common] Calculus: Limits, sums and integrals with explicit bounds.
  DONT: lim n->inf sum 1/k^2
  DO: \lim_{n\to\infty}\sum_{k=1}^{n}\frac{1}{k^2}
- FLD-02 [Recommended; Common] Linear algebra: pmatrix for matrices, \det, transpose as ^{\top}.
  DONT: \begin{array}{cc}a&b\\c&d\end{array}, A^T
  DO: \begin{pmatrix} a & b \\ c & d \end{pmatrix},\ \det A,\ A^{\top}
- FLD-03 [Recommended; Common] Probability and statistics: \Pr is built in. Frequent \mathbb{E} and \operatorname{Var} are declared once (MAC-06): \newcommand{\E}{\mathbb{E}}, \DeclareMathOperator{\Var}{Var}.
  DONT: P(X>0), E[X], Var X
  DO: \Pr(X>0),\ \E[X],\ \Var(X)
- FLD-04 [Recommended; Common] Sets and logic: Symbols, not words.
  DONT: A c B, for all x exists y
  DO: A\subseteq B,\ \forall x\ \exists y,\ P\implies Q
- FLD-05 [Recommended; Common] Binomials: \binom, not a hand-built fraction.
  DONT: \frac{n!}{k!(n-k)!}
  DO: \binom{n}{k}
- FLD-06 [Optional; Common] Floor and ceiling: Dedicated delimiters.
  DONT: [x]
  DO: \lfloor x\rfloor,\ \lceil x\rceil
- FRC-01 [Recommended; Common] Fraction size: \tfrac inline, \dfrac in text-size contexts, \frac in display.
  DONT: $\frac{1}{2}$ in a sentence
  DO: $\tfrac12$ in a sentence
- FRC-02 [Recommended; Common] \limits and \nolimits: Force limits above/below in inline math with \limits.
  DONT: $\sum_{k=1}^{n}$
  DO: $\sum\limits_{k=1}^{n}$
- FRC-03 [Recommended; Common] \substack: Several conditions under one sum.
  DONT: \sum_{i<j, j<n}
  DO: \sum_{\substack{i<j\\ j<n}}
- FRC-04 [Recommended; Common] No deeply nested fractions: Rewrite with powers or a slash.
  DONT: \frac{1}{1+\frac{1}{1+x}}
  DO: 1/\bigl(1+(1+x)^{-1}\bigr)
- FRC-05 [Optional; Common] \nicefrac: Compact fractions in running text (package nicefrac).
  DONT: 1/2 of the data
  DO: \nicefrac{1}{2} of the data
- THM-01 [Required; Book/Report] Short environment names: Book/Report, Homework and Beamer: use thm lem prop cor defi rem ex. Never name an environment def, not or note. (Article uses full names, see THM-12.)
  DONT: \newtheorem{def}{Definition}
  DO: \newtheorem{defi}[thm]{Definition}
- THM-03 [Required; Common] Theorem styles and counter: plain / definition / remark styles; one shared counter numbered within section.
  DONT: \newtheorem{lem}{Lemma}
  DO: \theoremstyle{plain} ⏎ \newtheorem{thm}{Theorem} ⏎ \newtheorem{lem}[thm]{Lemma} ⏎ \numberwithin{thm}{section}
- THM-05 [Required; Common] Proofs: Use proof; \qedhere inside equation* when the proof ends in display math.
  DONT: \textbf{Proof.} ... $\square$
  DO: \begin{proof} ⏎   ... ⏎   \begin{equation*} ⏎     a=b. \qedhere ⏎   \end{equation*} ⏎ \end{proof}
- THM-02 [Required; Book/Report] Name equals label prefix: Book/Report, Homework and Beamer: the label prefix is the environment name (defi, not def).
  DONT: \begin{defi}\label{def_sec3:2}
  DO: \begin{defi}\label{defi_sec3:2}
- THM-04 [Required; Book/Report] Shared counter: All theorem-like environments count together (Book/Report, Homework, Beamer). Article does the same with [theorem].
  DONT: \newtheorem{lem}{Lemma}
  DO: \newtheorem{lem}[thm]{Lemma}
- THM-06 [Required; Common] Localise \crefname (Vietnamese): Every environment gets \crefname and \Crefname with a capitalised name, so \cref prints Example 3.6, not example 3.6. English Article needs none: cleveref already knows the full names.
  DONT: % \cref prints "Theorem" in a Vietnamese text
  DO: \crefname{thm}{Định lý}{Định lý}\Crefname{thm}{Định lý}{Định lý}  % capitalised, so \cref prints Định lý 3.6
- THM-12 [Required; Article] Article: full environment names only: Article uses only theorem, lemma, proposition, corollary, definition, example, remark and proof. No abbreviations, and no extra environments unless asked. Label prefixes stay short (thm lem prop cor defi rem ex).
  DONT: \begin{thm}\label{thm_sec3:6} ⏎   ... ⏎ \end{thm}
  DO: \begin{theorem}\label{thm_sec3:6} ⏎   ... ⏎ \end{theorem}
- THM-07 [Recommended; Book/Report] Long names stay commented: Book/Report, Homework and Beamer: enable them only when needed. Article uses full names only.
  DONT: \newtheorem{theorem}[thm]{Theorem}  % always on
  DO: %\newtheorem{theorem}[thm]{Theorem}\crefalias{theorem}{thm}
- THM-08 [Recommended; Common] Self-contained statements: State all hypotheses inside the environment.
  DONT: Then the claim holds.
  DO: Let $f\colon[0,1]\to\mathbb{R}$ be continuous. Then $f$ is bounded.
- THM-10 [Recommended; Common] prob in Homework: Homework: own counter, theorems numbered per problem. Elsewhere prob shares the theorem counter and is commented.
  DONT: \newtheorem{prob}[thm]{Problem}  % in homework
  DO: \newtheorem{prob}{Problem} ⏎ \newtheorem{thm}{Theorem}[prob]
- THM-11 [Required; Common] Layout of theorems and proofs: The proof sits right under its statement with no blank line. Every other block (thm, lem, prop, cor, defi, rem, ex, paragraph) is separated by exactly one blank line.
  DONT: \begin{thm} ⏎   ... ⏎ \end{thm} ⏎  ⏎ \begin{proof} ⏎   ... ⏎ \end{proof} ⏎ \begin{prop} ⏎   ... ⏎ \end{prop}
  DO: \begin{thm} ⏎   ... ⏎ \end{thm} ⏎ \begin{proof} ⏎   ... ⏎ \end{proof} ⏎  ⏎ \begin{prop} ⏎   ... ⏎ \end{prop}
- MAC-06 [Required; Common] Declare unfamiliar names once: A symbol or function name that is not in LaTeX (PSL, PGL, Hom, ...) and is used 2 or more times is declared once in the Custom names block: \newcommand{\PSL}{\mathrm{PSL}}. A name that takes an argument uses \DeclareMathOperator{\Hom}{Hom}, only when needed. Used once: write \mathrm{PSL} in place. Never redeclare an existing command.
  DONT: $\mathrm{PSL}_2(\mathbb{R})$ ... $\operatorname{PGL}_2$ ... $\mathrm{PSL}(2,q)$
  DO: % --- Custom names (add \newcommand lines here only) --- ⏎ \newcommand{\PSL}{\mathrm{PSL}} ⏎ \newcommand{\PGL}{\mathrm{PGL}} ⏎ \DeclareMathOperator{\Hom}{Hom} ⏎ % then ⏎ $\PSL_2(\mathbb{R})$ ... $\PGL_2$ ... $\PSL(2,q)$
- MAC-07 [Required; Common] Templates have no macros: Templates ship with no macros. Never use a macro (\R, \abs, \norm, \E, \dd, ...) that is not declared. A frequent symbol is declared exactly as in the Macro Pack (same command name, same definition). With a template that follows the rules, add lines only to the Custom names block; with no template, or one that breaks the rules, rewrite the whole preamble.
  DONT: $x\in\R^n$   % \R was never declared
  DO: % --- Custom names (add \newcommand lines here only) --- ⏎ \newcommand{\R}{\mathbb{R}} ⏎ % then ⏎ $x\in\R^n$
- MAC-01 [Required; Common] Macros: \newcommand or \DeclareMathOperator, never \def.
  DONT: \def\R{\mathbb R}
  DO: \newcommand{\R}{\mathbb{R}}
- MAC-02 [Required; Common] Do not override commands: Pick a new name instead of redefining.
  DONT: \newcommand{\vec}[1]{\mathbf{#1}}
  DO: \newcommand{\vect}[1]{\mathbf{#1}}
- MAC-03 [Recommended; Common] Meaningful names: Short but readable macro names.
  DONT: \newcommand{\a}{\mathbb{R}}
  DO: \newcommand{\R}{\mathbb{R}}
- MAC-04 [Recommended; Common] Macros with arguments: Use DeclarePairedDelimiter instead of hand-made \left\right macros.
  DONT: \newcommand{\abs}[1]{\left|#1\right|}
  DO: \DeclarePairedDelimiter{\abs}{\lvert}{\rvert}
- MAC-05 [Optional; Common] mymath.sty is optional: Macros reused across many documents may be gathered into mymath.sty (Macro Pack tab), but templates never load it.
  DONT: \usepackage{mymath}   % loaded by the template
  DO: % --- Custom names (add \newcommand lines here only) --- ⏎ \newcommand{\PSL}{\mathrm{PSL}}
- VN-01 [Required; Common] pdfLaTeX Vietnamese: T5 fontenc and babel vietnamese.
  DONT: \usepackage[T1]{fontenc}
  DO: \usepackage[T5]{fontenc} ⏎ \usepackage[utf8]{inputenc} ⏎ \usepackage[vietnamese]{babel}
- VN-02 [Required; Common] XeLaTeX Vietnamese: fontspec and babel vietnamese.
  DONT: \usepackage[T5]{fontenc}
  DO: \usepackage{fontspec} ⏎ \setmainfont{Times New Roman} ⏎ \usepackage[vietnamese]{babel}
- VN-03 [Recommended; Common] Vietnamese names: Theorem names are Vietnamese in Vietnamese documents.
  DONT: \newtheorem{thm}{Theorem}
  DO: \newtheorem{thm}{Định lý}
- VN-04 [Recommended; Common] Dates and foreign names: Keep accents of foreign names; use \today with babel.
  DONT: Poincare, 8/11/2026
  DO: Poincar\'e, \today
- TAB-01 [Required; Common] Tables: booktabs, never \hline.
  DONT: \hline a & b \\ \hline
  DO: \toprule a & b \\ ⏎ \midrule c & d \\ ⏎ \bottomrule
- TAB-02 [Recommended; Common] Caption position: Caption above tables, below figures.
  DONT: \begin{table} ⏎ \begin{tabular}...\end{tabular} ⏎ \caption{...}
  DO: \begin{table} ⏎ \caption{...} ⏎ \begin{tabular}...\end{tabular}
- FIG-01 [Recommended; Common] Diagrams: tikz or pgfplots for plots instead of screenshots.
  DONT: \includegraphics{plot-screenshot.png}
  DO: \usepackage{tikz,pgfplots} ⏎ \pgfplotsset{compat=1.18}
- ALG-01 [Optional; Common] Algorithms: algorithm2e, not verbatim.
  DONT: \begin{verbatim} for i in range(n) \end{verbatim}
  DO: \usepackage[ruled,vlined]{algorithm2e}
- SLD-01 [Required; Beamer] One idea per frame: Every frame has a title and one idea (about 6 bullets or 2 display formulas at most). No allowframebreaks except on the references frame. One frame becomes one Slidev slide.
  DONT: \begin{frame}[allowframebreaks]{Proofs} ⏎   ... three theorems and five formulas ... ⏎ \end{frame}
  DO: \begin{frame}{Cauchy--Schwarz} ⏎   \begin{theorem}[Cauchy--Schwarz] ⏎     $\lvert\langle x,y\rangle\rvert\le\|x\|\,\|y\|$. ⏎   \end{theorem} ⏎ \end{frame}
- SLD-02 [Required; Beamer] Animations: \pause and [<+->] only: Overlays use only \pause and itemize or enumerate with [<+->]. Never \only, \uncover, \onslide, \alt or \visible. They become v-click and v-clicks.
  DONT: \only<2>{$x=1$} \uncover<3>{$x=2$}
  DO: First point. ⏎ \pause ⏎ Second point. ⏎  ⏎ \begin{itemize}[<+->] ⏎   \item one ⏎   \item two ⏎ \end{itemize}
- SLD-03 [Required; Beamer] Math that KaTeX understands: Formulas use only commands KaTeX supports. Several lines: $$ with aligned inside, never align or equation. No \label, \eqref, \tag, \DeclareMathOperator or tikz-cd; write \operatorname{lcm}.
  DONT: \begin{align} ⏎   a &= b \label{e1} ⏎ \end{align}
  DO: $$ ⏎   \begin{aligned} ⏎     a &= b \\ ⏎       &= c. ⏎   \end{aligned} ⏎ $$
- SLD-04 [Required; Beamer] Simple macros only: Only \newcommand{\R}{\mathbb{R}} or with an argument #1. No conditionals, no packages, no \def, no \renewcommand. Each macro becomes one KaTeX macro in setup/katex.ts.
  DONT: \def\R{\mathbb R} ⏎ \newcommand{\abs}[1]{\left|#1\right|}
  DO: \newcommand{\R}{\mathbb{R}} ⏎ \newcommand{\abs}[1]{\lvert #1\rvert}
- SLD-05 [Required; Beamer] Figures are PNG or SVG files: Figures are image files in figures/, inserted with \includegraphics. Never TikZ inside a frame: draw it separately and export it.
  DONT: \begin{tikzpicture} ... \end{tikzpicture}
  DO: \includegraphics[width=0.6\textwidth]{figures/curve.png}
- SLD-06 [Required; Beamer] Unnumbered theorems, full names: Use theorem, lemma, proposition, corollary, definition, example, remark. No numbers, no labels; the result name goes in [...].
  DONT: \begin{thm}\label{thm_sec1:1}
  DO: \begin{theorem}[Zorn] ⏎   ... ⏎ \end{theorem}
- SLD-07 [Required; Beamer] Plain text styling: Only \textbf, \emph, \alert and \texttt. No \color, \textcolor, font sizes, \vspace, \hspace, \hfill or \\ line breaks.
  DONT: \textcolor{red}{important}\vspace{1em}
  DO: \alert{important}
- SLD-08 [Required; Beamer] Plain lists: itemize and enumerate with default markers, at most two levels. No custom labels such as (i) or (a).
  DONT: \begin{enumerate}[(i)]
  DO: \begin{enumerate} ⏎   \item ... ⏎ \end{enumerate}
- SLD-09 [Recommended; Beamer] Columns and tables: At most two columns, each a single block. Tables are small; no \multirow or \multicolumn.
  DONT: \begin{columns} three columns \end{columns}
  DO: \begin{columns} ⏎   \column{0.5\textwidth} ... ⏎   \column{0.5\textwidth} ... ⏎ \end{columns}
- SLD-10 [Recommended; Beamer] References as a plain frame: No \cite or bibliography. Cite in words, (Smith, 2020), and list sources on the last frame with itemize.
  DONT: \cite{smith2020}
  DO: (Smith, 2020) ⏎ % last frame ⏎ \begin{itemize} ⏎   \item J. Smith, \emph{An example}, 2020. ⏎ \end{itemize}
- SLD-11 [Recommended; Beamer] Speaker notes with \note: Speaker notes use \note{...}. They become the notes comment of the Slidev slide.
  DONT: % say this slowly
  DO: \note{Say this slowly.}
- SLD-12 [Recommended; Beamer] Default theme: Keep the default theme. No \setbeamercolor, \setbeamerfont or custom \usetheme.
  DONT: \usetheme{Madrid} ⏎ \setbeamercolor{title}{fg=red}
  DO: \usetheme{default}
- SLD-13 [Recommended; Beamer] Topic directive: Optional first comment of the preamble: %! topic: with one of algebra, analysis, geometry, probability, number-theory, applied. It sets the accent colour and the effects of the Slidev deck. LaTeX ignores it; without it the AI infers the topic.
  DONT: %\usetheme{default}  % no topic given
  DO: %! topic: analysis ⏎ \usetheme{default}
- SLD-14 [Recommended; Beamer] Layout directive: A comment on the line before a frame picks the Slidev layout: statement (one main result alone), fact (one number or short claim in large type), center, two-cols, section, image-right.
  DONT: \begin{frame}{Main result}  % plain frame
  DO: %! layout: statement ⏎ \begin{frame}{Main result}
- SLD-15 [Recommended; Beamer] Reveal directive: %! reveal: lines before a display formula makes the rows of aligned appear one by one in Slidev ($$ {1|2|3|all}). Write each row on its own source line.
  DONT: $$ ⏎   \begin{aligned} ⏎   a &= b \\ ⏎   &= c ⏎   \end{aligned} ⏎ $$
  DO: %! reveal: lines ⏎ $$ ⏎   \begin{aligned} ⏎   a &= b \\ ⏎   &= c ⏎   \end{aligned} ⏎ $$
- SLD-16 [Recommended; Beamer] Interactive directive: A comment before a frame asks for an interactive figure: plot (function with sliders) or geo (draggable points). Use it only when varying a parameter explains the idea; at most 3 per talk. Without directives the AI decides itself.
  DONT: \begin{frame}{Amplitude and frequency}  % static
  DO: %! interactive: plot fn=a*sin(b*x) params=a:0..3:1,b:1..5:1 ⏎ %! interactive: geo points=-3,-1;3,-1;0,3 shapes=polygon,circumcircle,centroid
- SLX-01 [Required; Beamer] Fonts: Mali for text and JetBrains Mono for code, bundled with @fontsource and loaded with provider: none. Never a font from a CDN.
  DONT: fonts: ⏎   sans: Roboto ⏎   provider: google
  DO: fonts: ⏎   sans: Mali ⏎   mono: JetBrains Mono ⏎   provider: none
- SLX-02 [Required; Beamer] One accent colour: Near-monochrome slides plus one accent, set once as --sd-accent from the topic: algebra #8C2F39, analysis #1F3A93, geometry #1F6F6B, probability #B7791F, number theory #6B3E7C, applied #3F5B73.
  DONT: color: red; background: yellow
  DO: --sd-accent: #1F3A93;  /* analysis */
- SLX-03 [Recommended; Beamer] Fixed colour meaning: Accent = definitions and main results; red #b4452f = warnings; grey = examples and notes. No other colours.
  DONT: <Block kind="example" class="text-green-600">
  DO: <Block kind="alert" title="Careful">
- SLX-04 [Recommended; Beamer] No decoration: No emoji, clip-art, gradients, shadows or background images.
  DONT: # Limits 🚀
  DO: # Limits
- SLX-05 [Required; Beamer] One idea per slide: About 40 words at most. Split a crowded frame into two slides.
  DONT: # Limits and continuity and compactness ⏎ (three definitions, two theorems)
  DO: # Limits ⏎ (one definition) ⏎  ⏎ --- ⏎  ⏎ # Continuity
- SLX-06 [Recommended; Beamer] Main result alone: A main result goes on its own slide with layout: statement; a single number or claim uses layout: fact.
  DONT: # Result ⏎  ⏎ Some text, a figure and the theorem together.
  DO: --- ⏎ layout: statement ⏎ --- ⏎  ⏎ # Theorem ⏎  ⏎ $$\|Tx\|\le\|T\|\,\|x\|$$
- SLX-07 [Recommended; Beamer] Theorem styles: theorem, lemma, proposition = left bar; definition = outline; example, remark = grey. The Theorem component does this from type=.
  DONT: <Theorem type="definition" class="border-red-500">
  DO: <Theorem type="definition" title="Continuity">
- SLX-08 [Recommended; Beamer] Step reveal of derivations: Multi-row derivations use $$ {1|2|3|all}, one row of aligned per source line.
  DONT: <v-click>$a=b$</v-click> ⏎ <v-click>$a=c$</v-click>
  DO: $$ {1|2|all} ⏎ \begin{aligned} ⏎ a &= b \\ ⏎ &= c ⏎ \end{aligned} ⏎ $$
- SLX-09 [Recommended; Beamer] Emphasis inside formulas: Inside a formula use \color{...}, \boxed, \underbrace or \cancel. v-mark is for words only, at most 2 per slide.
  DONT: <span v-mark.circle>$x^2$</span>
  DO: $\boxed{x^2}$  and  <span v-mark.underline>Lipschitz</span>
- SLX-10 [Recommended; Beamer] Transitions: fade everywhere; slide-left only for a layout: section slide.
  DONT: transition: zoom-out
  DO: transition: fade
- SLX-11 [Recommended; Beamer] Few clicks: At most 5 clicks per slide, only for logical steps.
  DONT: <v-click> x 9
  DO: <v-clicks> ... </v-clicks>  (at most 5 items)
- SLX-12 [Recommended; Beamer] Light motion: v-motion only to enter a slide element (12 px, 0.4 s). No looping, bouncing or spinning.
  DONT: v-motion :enter="{ y: 0, scale: 1.2, rotate: 360 }"
  DO: v-motion :initial="{ y: 12, opacity: 0 }" :enter="{ y: 0, opacity: 1, transition: { duration: 400 } }"
- SLX-13 [Recommended; Beamer] Before and after: Use <v-switch> for before/after states and magic-move for changing code.
  DONT: two slides that differ by one line
  DO: <v-switch> ⏎   <template #1>Before</template> ⏎   <template #2>After</template> ⏎ </v-switch>
- SLX-14 [Recommended; Beamer] Interactive slides: At most 3 per talk, only when varying a parameter or dragging a point explains the idea. The initial state is a meaningful figure (PDF export shows it) and one line says what to drag.
  DONT: an interactive plot on every slide
  DO: <Plot fn="a*sin(b*x)" :params="{a:[0,3,1]}" caption="Drag a." />
- SLX-15 [Required; Beamer] Bundled libraries: function-plot and jsxgraph come from npm and are bundled; never load a library from a CDN at runtime. Add three.js only for real 3D content.
  DONT: <script src="https://cdn.jsdelivr.net/npm/function-plot">
  DO: import * as FP from 'function-plot'
- SLX-16 [Optional; Beamer] Math font: The Euler math font is on by default (euler-katex.css: letters and digits only, offline). Delete the @import line in style.css to return to the default KaTeX font.
  DONT: @import './euler-katex.css';  /* wanted default KaTeX? */
  DO: /* style.css: remove the line above for default KaTeX */

## Common mistakes
- DONT \(x\)  =>  DO $x$
- DONT \[ x \]  =>  DO $$ x $$
- DONT sin x  =>  DO \sin x
- DONT \int f(x)dx  =>  DO \int f(x)\,\mathrm{d}x
- DONT |x|  =>  DO \lvert x\rvert
- DONT <x,y>  =>  DO \langle x,y\rangle
- DONT \{x | x>0\}  =>  DO \{x \mid x>0\}
- DONT f: A\to B  =>  DO f\colon A\to B
- DONT 1,2,...,n  =>  DO 1,2,\dots,n
- DONT a*b, 3 x 4  =>  DO a\cdot b, 3\times 4
- DONT \def\R{\mathbb R}  =>  DO \newcommand{\R}{\mathbb{R}}
- DONT \begin{eqnarray}  =>  DO \begin{align*}
- DONT \begin{equation} (no label)  =>  DO \begin{equation*}
- DONT Theorem~\ref{thm_sec3:6}  =>  DO \cref{thm_sec3:6}
- DONT \hline  =>  DO \toprule \midrule \bottomrule
- DONT cleveref loaded before hyperref  =>  DO cleveref loaded last
- DONT \begin{def}  =>  DO \begin{defi}
- DONT \label{sec:intro}  =>  DO \label{sec1}
- DONT $x if y$  =>  DO $x \text{ if } y$
- DONT (\frac{a}{b})  =>  DO \left(\frac{a}{b}\right)
- DONT \cref{eq_sec3:2}  =>  DO \eqref{eq_sec3:2}
- DONT \leq, \geq  =>  DO \le, \ge
- DONT \Vert v\Vert  =>  DO \|v\|
- DONT (a,b)=1  =>  DO \gcd(a,b)=1
- DONT [a,b]=12  =>  DO \lcm(a,b)=12
- DONT A \Rightarrow B  =>  DO A \implies B
- DONT A \Leftrightarrow B  =>  DO A \iff B
- DONT \begin{proof} \begin{enumerate}  =>  DO \begin{proof} \mbox{ } (blank line) \begin{enumerate}
- DONT \mathrm{PSL}_2(\mathbb{R})  =>  DO \PSL_2(\mathbb{R})
- DONT \usepackage[hidelinks]{hyperref}  =>  DO \usepackage{hyperref}
- DONT \only<2>{$x=1$}  =>  DO \pause
- DONT \textcolor{red}{x}  =>  DO \alert{x}
- DONT \begin{align}  a&=b \end{align}   % in Beamer  =>  DO $$ \begin{aligned} a&=b \end{aligned} $$

## Final checklist
- [ ] The document compiles without errors; Overfull/Underfull warnings were checked.
- [ ] Article, Homework, Beamer: the thebibliography block is at the end of the file and the document was compiled twice. Book/Report: refs.bib sits next to main.tex and bibtex was run. No "undefined citation" warnings.
- [ ] Every \label is cited, and every cited label exists.
- [ ] Labels follow the convention for the document type (Article or Book/Report).
- [ ] Only $...$ and $$...$$ are used; no \( \) or \[ \].
- [ ] Unlabelled equations use equation*, align* or $$.
- [ ] Operators, the differential d, and constants e, i are upright.
- [ ] cleveref is loaded last; equations are cited with \eqref, everything else with \cref / \Cref.
- [ ] Theorem environments use the short names and one shared counter.
- [ ] Vietnamese documents: the engine matches the preamble and the names are localised.
- [ ] Paragraphs are single lines (new paragraph = two Enters, used sparingly); $$ sits on its own lines; proof is right under its statement.
- [ ] Anything numbered uses enumerate: (a) by default, (i) inside theorems.
- [ ] Beamer: only the constructs of SLD-01 to SLD-12 (needed to convert the talk to Slidev).

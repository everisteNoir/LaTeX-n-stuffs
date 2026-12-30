# Vietnamese exam
- Put the three files in one folder: Template_De_Kiem_Tra.tex (main file), Setup_DeKiemTra.tex (packages and question commands) and Header1st.tex (exam header and footer).
- Compile Template_De_Kiem_Tra.tex with pdfLaTeX. It uses vietnam and mathptmx; no bibliography is needed.
- Edit the \newcommand block at the top of Template_De_Kiem_Tra.tex (school, exam name, school year, subject, class, duration, exam code). Header1st.tex reads those values; the page total is counted automatically, so compile twice.
- Part heading: \phan{PHẦN I.}{instruction}.
- Multiple choice with four answers in one row: \cau{question}{A}{B}{C}{D}. Long answers, two per row: \cauh{question}{A}{B}{C}{D}. With a figure on the right (30% width): \cauhoibenhinh{question}{A}{B}{C}{D}{figure.png}.
- True/false question: \cauds{question}{a}{b}{c}{d}. Short answer: \cautln{question}.
- Answers: write \dapan{B} after a question. They are printed only when \hiendapantrue is on (teacher copy).
- Every argument must be wrapped in braces, and the figure file must sit in the same folder as the main file.
- Question numbers come from the counter socau and keep running through the file. Use \setcounter{socau}{0} to restart (for example for a second exam code).
- Exam files do not follow the label and cleveref rules of the style guide; those apply to Article, Book/Report, Beamer and Homework.

## Template: Exam (Đề kiểm tra) · pdfLaTeX · VI
Return the finished document as complete files that compile. Copy the preamble below exactly; replace the placeholders and add the content.

### Template_De_Kiem_Tra.tex
```latex
\documentclass[12pt,a4paper]{article}
\input{Setup_DeKiemTra}

\newcommand{\CoQuan}{[CƠ QUAN QUẢN LÝ]}
\newcommand{\DiaPhuong}{[ĐỊA PHƯƠNG]}
\newcommand{\TenTruong}{[TÊN TRƯỜNG]}
\newcommand{\KyThi}{[TÊN KỲ KIỂM TRA]}
\newcommand{\NamHoc}{[NĂM HỌC]}
\newcommand{\MonHoc}{[MÔN HỌC]}
\newcommand{\Lop}{[LỚP]}
\newcommand{\ThoiGian}{[số]}
\newcommand{\MaDe}{[mã đề]}

\begin{document}
\input{Header1st}

\phan{PHẦN I.}{Thí sinh trả lời từ câu 1 đến câu 12.}

\cau{Tập nghiệm của phương trình $x^2-1=0$ là}
  {$\{1\}$}{$\{-1\}$}{$\{-1;1\}$}{$\emptyset$}
\dapan{C}

\phan{PHẦN II.}{Câu trắc nghiệm đúng sai.}

\cauds{Cho hàm số $f(x)=x^2$.}
  {$f(0)=0$.}{$f$ là hàm số lẻ.}{$f(x)\ge 0$ với mọi $x$.}{$f$ đồng biến trên $\mathbb{R}$.}
\dapan{a) Đ, b) S, c) Đ, d) S}

\phan{PHẦN III.}{Câu trắc nghiệm trả lời ngắn.}

\cautln{Tính $2+3$.}
\dapan{5}

\end{document}
```

### Setup_DeKiemTra.tex
```latex
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amsxtra,amssymb,amsthm} 
\usepackage{geometry}
\usepackage{graphicx}
\usepackage{tikz} 
\usepackage{multicol} 
\usepackage{enumitem} 
\usepackage{mathptmx} 
\usepackage{fancyhdr}
\usetikzlibrary{patterns}
\usepackage{tasks} 

\geometry{top=1.5cm, bottom=1.5cm, left=1.5cm, right=1.5cm}

\settasks{
	label=\textbf{\Alph*.}, 
	label-width=1.5em,
	item-indent=2em, 
	column-sep=1em,
	after-item-skip=0.1em, % Khoảng cách giữa các dòng đáp án (nếu rớt dòng)
	after-skip=-0.5em,     % QUAN TRỌNG: Kéo phần dưới lên một chút
	before-skip=0.2em      % Khoảng cách từ câu hỏi xuống đáp án
}
\newcounter{socau} % Tạo biến đếm tên là 'socau'

\newcommand{\cau}[5]{
	\vspace{0.2cm} % Cách câu trên một chút cho thoáng
	\stepcounter{socau} % Tăng số thứ tự lên 1
	\noindent \textbf{Câu \thesocau.} #1 % In ra: Câu 1. [Nội dung]
	\begin{tasks}(4) % Mặc định 4 cột
		\task #2
		\task #3
		\task #4
		\task #5
	\end{tasks}
}

\newcommand{\cauh}[5]{
	\vspace{0.2cm}
	\stepcounter{socau}
	\noindent \textbf{Câu \thesocau.} #1
	\begin{tasks}(2) % Chia 2 cột
		\task #2
		\task #3
		\task #4
		\task #5
	\end{tasks}
}
\newcommand{\cauhoibenhinh}[6]{
	\vspace{0.2cm} % Khoảng cách tách biệt với câu trên
	\noindent
	\begin{minipage}[t]{0.7\linewidth} % Bên trái chứa CHỮ
		\vspace{0pt} 
		\stepcounter{socau} 
		\textbf{Câu \thesocau.} #1
		\begin{tasks}(2) % Tự động chia 2 cột đáp án cho gọn
			\task #2
			\task #3
			\task #4
			\task #5
		\end{tasks}
	\end{minipage}
	\hfill
	\begin{minipage}[t]{0.30\linewidth} % Bên phải chứa HÌNH
		\vspace{0pt}
		\centering
		\includegraphics[width=\linewidth, keepaspectratio]{#6}
	\end{minipage}
	\vspace{0.2cm}
}

\newcommand{\phan}[2]{
	\vspace{0.3cm}
	\noindent \textbf{#1} #2
	\vspace{0.2cm}
}

\usepackage{lastpage} % tổng số trang: \pageref{LastPage}

\newif\ifhiendapan
\newcommand{\dapan}[1]{\ifhiendapan\par\vspace{0.6em}\noindent{\bfseries Đáp án: #1}\par\fi}

\newcommand{\cauds}[5]{
	\vspace{0.2cm}
	\stepcounter{socau}
	\noindent \textbf{Câu \thesocau.} #1
	\begin{enumerate}[label=\alph*), leftmargin=2em, nosep]
		\item #2
		\item #3
		\item #4
		\item #5
	\end{enumerate}
}

\newcommand{\cautln}[1]{
	\vspace{0.2cm}
	\stepcounter{socau}
	\noindent \textbf{Câu \thesocau.} #1
	\par\noindent Trả lời: \dotfill\par
}
```

### Header1st.tex
```latex
\pagestyle{fancy}
\fancyhf{}
\fancyfoot[C]{Trang \thepage/\pageref{LastPage} - Mã đề \MaDe{}} % Chân trang: số trang và mã đề
\renewcommand{\headrulewidth}{0pt}

\noindent
\begin{minipage}[t]{0.45\textwidth}
	\centering
	\textbf{\CoQuan{}}\\
	\textbf{\DiaPhuong{}}\\
	\textbf{\TenTruong{}}\\[-1.7ex] % Kéo dòng kẻ lên sát tên trường
	\rule{3cm}{0.6pt} \\
	\vspace{0.1cm} % Chỉnh khoảng cách từ dòng kẻ xuống chữ ĐỀ CHÍNH THỨC
	\textbf{ĐỀ CHÍNH THỨC} \\
	\textit{(Đề có \pageref{LastPage} trang)}
\end{minipage}
\hfill
\begin{minipage}[t]{0.55\textwidth}
	\centering
	\textbf{\KyThi{} NĂM HỌC \NamHoc{}} \\
	\textbf{MÔN: \MonHoc{} - Lớp \Lop{}} \\
	\textit{(Thời gian làm bài: \ThoiGian{} phút)} \\
	\textbf{\textit{Học sinh làm bài trên giấy kiểm tra}}
	\vspace{0.3cm}\\
	\begin{flushright}
		\fbox{\textbf{Mã đề: \MaDe{}}} % Khung mã đề
	\end{flushright}
\end{minipage}

\vspace{0.2cm}
\hrule
\vspace{0.3cm}
```

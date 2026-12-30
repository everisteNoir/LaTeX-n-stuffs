#!/usr/bin/env python3
"""Create a LaTeX project from a bundled template, so nobody has to retype a preamble.

  python3 new.py list
  python3 new.py article-xe-vi OUT --title "..." --author "..." --body body.tex

--body    file with the content only (no preamble). Book and workspace: repeat it, one file per chapter.
--macros  file with \\newcommand lines, placed in the Custom names block.
--bib     refs.bib for book and workspace.
--set     NAME=VALUE changes any \\newcommand{\\NAME}{...} or \\NAME{...} of the template (repeatable).
"""
import argparse
import re
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FIELDS = {  # first name that exists in the template wins
    "title": ["DocTitle", "Course", "KyThi", "title"],
    "subtitle": ["DocSubtitle"],
    "author": ["DocAuthor", "StudentName", "author"],
    "institution": ["DocInstitution", "TenTruong", "institute"],
}
# type: (main file, start line, end line); the content goes between the two lines
BODY = {
    "article": ("main.tex", r"\\maketitle", r"%?\\begin\{thebibliography\}.*|\\end\{document\}"),
    "homework": ("main.tex", r"\\maketitle", r"%% .*|\\end\{document\}"),
    "beamer": ("main.tex", r"  \\tableofcontents", r"\\end\{document\}"),
    "exam": ("Template_De_Kiem_Tra.tex", r"\\input\{Header1st\}", r"\\end\{document\}"),
    "book-pdf": ("main.tex", r"\\tableofcontents", r"%% .*"),
}


def fail(msg):
    sys.exit("error: " + msg)


def set_field(files, names, value):
    for name in names:
        for pat in (r"^(\\newcommand\{\\%s\}\{).*?(\})(?=\s*(?:%%.*)?$)" % name, r"^(\\%s\{).*?(\})(?=\s*(?:%%.*)?$)" % name):
            for path, text in files.items():
                new, n = re.subn(pat, lambda m: m[1] + value + m[2], text, count=1, flags=re.M)
                if n:
                    files[path] = new
                    return True
    return False


def line_at(lines, pattern, start=0):
    for i in range(start, len(lines)):
        if re.fullmatch(pattern, lines[i]):
            return i
    fail("template marker not found: " + pattern)


def put_body(files, kind, body):
    path, first, last = BODY[kind]
    lines = files[path].split("\n")
    a = line_at(lines, first)
    if kind == "beamer":
        a = line_at(lines, r"\\end\{frame\}", a)
    b = line_at(lines, last, a + 1)
    tail = lines[b:]
    if "\\begin{thebibliography}" in body:  # the content brings its own bibliography
        tail = tail[line_at(tail, r"\\end\{document\}"):]
    files[path] = "\n".join(lines[: a + 1] + ["", body.strip("\n"), ""] + tail)


def put_chapters(files, bodies, folder, main):
    for i, body in enumerate(bodies, 1):
        root = ("../" if folder else "") + main
        files["%schapter%d.tex" % (folder, i)] = "%% !TEX root = %s\n\n%s\n" % (root, body.strip("\n"))
    lines = [x for x in files[main].split("\n") if not re.fullmatch(r"%\\input\{.*chapter\d+\}", x)]
    at = line_at(lines, r"\\input\{.*chapter1\}")
    lines[at : at + 1] = ["\\input{%schapter%d}" % (folder, i) for i in range(1, len(bodies) + 1)]
    files[main] = "\n".join(lines)


def main():
    ids = sorted(p.name for p in ASSETS.iterdir() if p.is_dir())
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("template", help="list, or one of: " + ", ".join(ids))
    ap.add_argument("out", nargs="?", help="output folder")
    for f in FIELDS:
        ap.add_argument("--" + f)
    ap.add_argument("--body", action="append", default=[])
    ap.add_argument("--macros")
    ap.add_argument("--bib")
    ap.add_argument("--set", action="append", default=[], metavar="NAME=VALUE")
    ap.add_argument("--force", action="store_true", help="overwrite existing files")
    a = ap.parse_args()
    if a.template == "list":
        print("\n".join(ids))
        return
    if a.template not in ids:
        fail("unknown template %s; choose one of: %s" % (a.template, ", ".join(ids)))
    if not a.out:
        fail("give an output folder")

    src = ASSETS / a.template
    files = {}
    for p in sorted(src.rglob("*")):
        if p.is_file():
            files[p.relative_to(src).as_posix().replace("dot-", ".")] = p.read_text(encoding="utf-8")
    kind = "book-pdf" if a.template.startswith("book-pdf") else a.template.split("-")[0]
    multi = kind in ("book", "workspace")
    folder = "my-notes/" if kind == "workspace" else ""
    root = "my-notes.tex" if kind == "workspace" else BODY[kind][0] if kind in BODY else "main.tex"
    read = lambda f: Path(f).read_text(encoding="utf-8")

    bodies = [read(f) for f in a.body]
    for b in bodies:
        if "\\documentclass" in b or "\\begin{document}" in b:
            fail("--body must hold the content only, without preamble or \\begin{document}")
    if len(bodies) > 1 and not multi:
        fail("only book-xe and workspace take more than one --body")

    for f, names in FIELDS.items():
        v = getattr(a, f)
        if v is not None and not set_field(files, names, v):
            print("note: this template has no field for --" + f)
    for s in a.set:
        name, eq, v = s.partition("=")
        if not eq or not set_field(files, [re.escape(name.lstrip("\\"))], v):
            fail("cannot set " + s)

    if a.macros:
        for path, text in files.items():
            m = re.search(r"^% --- Custom names .*$", text, re.M)
            if m:
                files[path] = text[: m.end()] + "\n" + read(a.macros).strip("\n") + text[m.end() :]
                break
        else:
            fail("this template has no Custom names block")

    if bodies:
        put_chapters(files, bodies, folder, root) if multi else put_body(files, kind, bodies[0])
    if kind in ("book", "book-pdf", "workspace"):
        if a.bib:
            files[folder + "refs.bib"] = read(a.bib)
        elif bodies:  # no sources: do not print the sample bibliography
            files.pop(folder + "refs.bib", None)
            files[root] = re.sub(r"^(\\(?:addcontentsline\{toc\}\{chapter\}|nocite|bibliography(?:style)?)\b.*)$", r"%\1", files[root], flags=re.M)
    elif a.bib:
        fail("this template keeps its bibliography inside the file: put thebibliography at the end of --body")

    out = Path(a.out)
    clash = [f for f in files if (out / f).exists()]
    if clash and not a.force:
        fail("already exists (use --force): " + ", ".join(clash))
    for f, text in files.items():
        (out / f).parent.mkdir(parents=True, exist_ok=True)
        (out / f).write_text(text, encoding="utf-8")
        print(out / f)
    engine = "pdflatex" if "-pdf-" in a.template else "xelatex"
    bib = " && bibtex " + root[:-4] if folder + "refs.bib" in files else ""
    print("compile: %s %s%s && %s %s && %s %s" % (engine, root, bib, engine, root, engine, root))


if __name__ == "__main__":
    main()

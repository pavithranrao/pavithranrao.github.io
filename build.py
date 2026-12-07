#!/usr/bin/env python3
"""Bare-bones page builder.

Converts notes/*.md into posts/*.html wrapped in the site template, and
regenerates assets/pygments.css (gruvbox light + dark, auto-switched).

Usage:  python3 build.py
"""

import re
from pathlib import Path

import markdown
from pygments import highlight as _highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import CppLexer, PythonLexer

ROOT = Path(__file__).parent

POSTS = [
    {
        "src": "notes/lora-illustrated.html",
        "out": "posts/lora-illustrated.html",
        "title": "LoRA, illustrated",
        "date": "2026-07-19",
        "desc": "An interactive demo of low-rank adaptation: freeze W, learn B×A.",
        "raw": False,
    },
    {
        "src": "notes/cpp-for-python.md",
        "out": "posts/cpp-for-python.html",
        "title": "C++ for Python programmers",
        "date": "2024-02-26",
        "desc": "Everyday Python idioms translated into modern C++, side by side.",
        "raw": False,
    },
    {
        "src": "notes/python-pattern-matching.md",
        "out": "posts/python-pattern-matching.html",
        "title": "Pattern matching in Python",
        "date": "2023-12-28",
        "desc": "Structural pattern matching (PEP 636) with worked examples.",
        "raw": False,
    },
]

MD_EXTENSIONS = ["fenced_code", "codehilite", "tables", "sane_lists"]
MD_CONFIG = {"codehilite": {"css_class": "codehilite", "guess_lang": False}}

_FMT = HtmlFormatter(nowrap=True)
_PY = PythonLexer()
_CPP = CppLexer()


def _hl(line: str, lexer) -> str:
    """One highlighted code line, no wrapper element."""
    line = line.rstrip()
    if not line:
        return ""
    return _highlight(line, lexer, _FMT).rstrip("\n")


def sbs_html(py_code: list, cpp_code: list) -> str:
    """wsdiff-style split view: one flat grid of gutter/code spans,
    Python left, C++ right, row aligned."""
    n = max(len(py_code), len(cpp_code))
    parts = ["<div class=\"sbs\">",
             "<div class=\"sbs-title\"><span>Python</span><span>C++</span></div>"]
    for i in range(n):
        for lang, code, lexer, side in (("Python", py_code, _PY, "left"),
                                        ("C++", cpp_code, _CPP, "right")):
            if i < len(code):
                parts.append(f'<span class="sbs-lineno sbs-{side}">{i + 1}</span>')
                parts.append(f'<span class="sbs-line sbs-{side}" data-lang="{lang}">'
                             f'{_hl(code[i], lexer)}</span>')
            else:
                # shorter side gets a shaded empty pane, like wsdiff's placeholders
                parts.append(f'<span class="sbs-lineno sbs-{side} sbs-empty"></span>')
                parts.append(f'<span class="sbs-line sbs-{side} sbs-empty"></span>')
    parts.append("</div>")
    return "\n".join(parts)


def pair_to_sbs(text: str) -> str:
    """Swap each adjacent python/cpp fence pair for a side-by-side table.
    Pairs separated by prose are left alone; stray 'Python'/'C++' label
    lines are dropped since the table headers carry that info now."""
    lines = text.split("\n")
    blocks = []
    i = 0
    while i < len(lines):
        m = re.match(r"^```(\w+)\s*$", lines[i])
        if m:
            j = i + 1
            code = []
            while j < len(lines) and not lines[j].startswith("```"):
                code.append(lines[j])
                j += 1
            blocks.append({"open": i, "lang": m.group(1), "code": code, "close": j})
            i = j + 1
        else:
            i += 1

    merges, used = [], set()
    for idx, b in enumerate(blocks):
        if b["lang"] != "python" or id(b) in used:
            continue
        nxt = next((c for c in blocks[idx + 1:] if id(c) not in used), None)
        if not nxt or nxt["lang"] != "cpp":
            continue
        between = lines[b["close"] + 1:nxt["open"]]
        if not all(l.strip() in ("", "C++") for l in between):
            continue
        merges.append((b, nxt))
        used.add(id(b))
        used.add(id(nxt))

    replacements = []
    for py, cpp in merges:
        start = py["open"]
        k = start - 1
        while k >= 0 and lines[k].strip() == "":
            k -= 1
        if k >= 0 and lines[k].strip() == "Python":
            start = k
        replacements.append((start, cpp["close"] + 1, sbs_html(py["code"], cpp["code"])))

    out, prev = [], 0
    for s, e, txt in sorted(replacements):
        out += lines[prev:s]
        out += [txt, ""]
        prev = e
    out += lines[prev:]
    out = [l for l in out if l.strip() not in ("Python", "C++")]
    return "\n".join(out)


def md_to_html(text: str) -> str:
    """Markdown -> HTML, stripping a leading H1 (the template renders it)."""
    text = re.sub(r"\A#\s+[^\n]*\n+", "", text.lstrip())
    text = pair_to_sbs(text)
    return markdown.markdown(text, extensions=MD_EXTENSIONS, extension_configs=MD_CONFIG)


def build_pygments_css() -> str:
    """Light tokens as default, dark tokens scoped to html[data-theme=dark]."""
    light = HtmlFormatter(style="gruvbox-light").get_style_defs(".codehilite")
    dark = HtmlFormatter(style="gruvbox-dark").get_style_defs(".codehilite")
    # strip the background rule; the site stylesheet owns container styling
    light = "\n".join(l for l in light.splitlines() if not l.startswith(".codehilite {"))
    dark_body = []
    for l in dark.splitlines():
        if l.startswith(".codehilite {"):
            continue
        sel, _, body = l.partition(" {")
        dark_body.append(f'html[data-theme="dark"] {sel} {{ {body}' if body else l)
    return (
        "/* Generated by build.py: gruvbox pygments, switched via data-theme */\n\n"
        + light
        + "\n\n"
        + "\n".join(dark_body)
        + "\n"
    )


def read_time(html: str) -> int:
    words = len(re.sub(r"<[^>]+>", " ", html).split())
    return max(1, round(words / 200))


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="color-scheme" content="light dark">
  <script>document.documentElement.setAttribute("data-theme",function(){{var t;try{{t=localStorage.getItem("theme")}}catch(e){{}}var d=t==="dark"||(t!=="light"&&matchMedia("(prefers-color-scheme: dark)").matches);return d?"dark":"light"}}());</script>
  <title>{title} · Pavi</title>
  <meta name="description" content="{desc}">
  <link rel="icon" type="image/png" href="{prefix}assets/favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;1,400&family=Crimson+Pro:ital,wght@0,400;0,600;1,400&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}assets/style.css">
  <link rel="stylesheet" href="{prefix}assets/pygments.css">
</head>
<body>
  <nav class="site-nav">
    <div class="site-nav-inner">
      <a class="nav-logo" href="{prefix}index.html">Pavi</a>
      <div class="nav-links">
        <a href="{prefix}writing.html">writing</a>
        <a href="{prefix}about.html">about</a>
        <button id="theme-toggle" class="theme-toggle" type="button" aria-label="Switch color theme">
          <svg class="icon-auto" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 1 0 18Z" fill="currentColor" stroke="none"/></svg>
          <svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32 1.41 1.41M2 12h2m16 0h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"/></svg>
          <svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79Z"/></svg>
        </button>
      </div>
    </div>
  </nav>

  <main class="page">
    <div class="wrap">
      <header class="article-head">
        <h1>{title}</h1>
        <div class="article-meta">
          <span>{date_long}</span>
          <span class="meta-dot"></span>
          <span>{minutes} min read</span>
        </div>
      </header>
      <article class="prose">
{content}
      </article>
      <p class="back-link"><a href="{prefix}writing.html">← All writing</a></p>
    </div>
  </main>

  <footer class="site-footer">
    <div class="site-footer-inner">
      <div class="site-footer-top">
        <p class="site-footer-brand">Pavi's Garden</p>
        <nav class="site-footer-links">
          <a href="{prefix}writing.html">Writing</a>
          <a href="{prefix}about.html">About</a>
          <a href="https://github.com/pavithranrao" target="_blank" rel="noreferrer">GitHub</a>
          <a href="https://www.linkedin.com/in/pavithran-ramachandran-9042aaa1/" target="_blank" rel="noreferrer">LinkedIn</a>
        </nav>
      </div>
      <p class="site-footer-note">© 2026 Pavithran Ramachandran</p>
    </div>
  </footer>

  <script src="{prefix}assets/site.js"></script>
</body>
</html>
"""


def main() -> None:
    (ROOT / "assets" / "pygments.css").write_text(build_pygments_css())
    for post in POSTS:
        src = ROOT / post["src"]
        html_body = md_to_html(src.read_text()) if not post["raw"] else src.read_text()
        year, month, day = post["date"].split("-")
        months = ["", "January", "February", "March", "April", "May", "June",
                  "July", "August", "September", "October", "November", "December"]
        date_long = f"{months[int(month)]} {int(day)}, {year}"
        page = TEMPLATE.format(
            title=post["title"],
            desc=post["desc"],
            prefix="../",
            date_long=date_long,
            minutes=read_time(html_body),
            content=html_body,
        )
        out = ROOT / post["out"]
        out.parent.mkdir(exist_ok=True)
        out.write_text(page)
        print(f"built {post['out']} ({len(page)} bytes)")


if __name__ == "__main__":
    main()

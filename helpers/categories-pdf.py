#!/usr/bin/env python3
"""
categories-pdf.py — print the whole Personal category tree on one page.

Reads the outline that opens categories.md's Personal Categories section, and
writes a one-page US Letter landscape PDF giving every category's name and
one-sentence summary, verbatim, in four columns. The type is the largest that
fits, between 6.5 and 8.6 points. A long area may continue in the next column,
but never in the middle of a category and its narrower categories. The date in
the upper right corner, in tiny type, is when these categories last changed: the
date of the commit that gave the outline its present names, summaries and order,
or today if that change is not committed yet.

Usage, from anywhere:
    python3 helpers/categories-pdf.py [output.pdf]

The default output is personal-categories.pdf in the repo root, which is kept in
git; it is replaced if it exists. Needs git, and Google Chrome, which lays out and prints the page; set CHROME to
its executable if it is not in the usual macOS place.

Exits 1, leaving any existing PDF alone, if an outline line cannot be parsed,
the tree does not fit at 6.5 points, the laid-out page does not hold exactly
the outline's categories at their levels, or the PDF is not one page.
"""
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SOURCE = REPO / "categories.md"
DEFAULT_OUT = REPO / "personal-categories.pdf"
CHROME = os.environ.get(
    "CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
NUMBERS = ("zero one two three four five six seven eight nine ten eleven twelve "
           "thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty").split()

PAGE = r"""<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Personal Categories</title><style>
@page{size:11in 8.5in;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html{background:#fff}
body{width:11in;height:8.5in;padding:.4in;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;color:#1a1a1a;overflow:hidden}
header{height:.36in;display:flex;align-items:baseline;gap:.14in}
h1{font-size:15pt;color:#1f4e79}header span{font-size:8.5pt;color:#444}header time{margin-left:auto;font-size:5.5pt;color:#666}
main{display:flex;gap:.2in;height:7.32in;line-height:1.22}
.c{flex:1 1 0;min-width:0;display:flex;flex-direction:column}
.c.s{justify-content:space-between}
section{padding-bottom:.75em}.c section:last-child{padding-bottom:0}
h2{font-size:1.24em;color:#1f4e79;border-bottom:.75pt solid #1f4e79;padding-bottom:.1em;margin-bottom:.2em}
ul{list-style:none;border-left:.5pt solid #aaa;margin:.2em 0 0 .25em;padding-left:.65em}
small{font-size:.75em;font-weight:400;color:#444}
li{margin-top:.22em}
</style><header><h1>Personal Categories</h1><span>The kinds of pods in one person’s life, in @@COUNT@@ areas</span><time>@@DATE@@</time></header>
<main>@@TREE@@</main><script>
const M=document.querySelector('main'),S=[...M.children],H=M.clientHeight-3;
// units: an area heading with its first entry, then each further top-level entry with its subtree
const U=[];S.forEach((s,k)=>{const u=s.querySelector(':scope>ul'),L=u?[...u.children]:[];
 // subtrees follow their li as sibling ul
 const g=[];L.forEach(x=>x.tagName=='LI'?g.push([x]):g[g.length-1].push(x));
 const n=Math.max(g.length,1);for(let i=0;i<n;i++)U.push({k,i,n,g:g[i]||[],h2:s.children[0].outerHTML,p:s.children[1].outerHTML})});
function build(cuts){M.innerHTML='';const e=[0,...cuts,U.length];
 for(let c=0;c<4;c++){const C=document.createElement('div');C.className='c';M.append(C);let sec,ul,k=-1;
  for(const u of U.slice(e[c],e[c+1])){if(u.k!=k){k=u.k;sec=document.createElement('section');
    sec.innerHTML=u.i?u.h2.replace('</h2>',' <small>continued</small></h2>'):u.h2+u.p;C.append(sec);ul=null}
   if(u.g.length){if(!ul){ul=document.createElement('ul');sec.append(ul)}u.g.forEach(x=>ul.append(x.cloneNode(true)))}}}
 return [...M.children].map(c=>c.lastChild?c.lastChild.getBoundingClientRect().bottom-c.getBoundingClientRect().top:0)}
function ok(a){const u=U[a];return u.i==0||(u.i>=2&&u.n-u.i>=2)}
function pack(T){const cuts=[];let st=0;
 for(let c=0;c<3;c++){let best=0;for(let e=st+1;e<U.length;e++){if(!ok(e))continue;
   const h=build([...cuts,e,...Array(2-c).fill(U.length)])[c];if(h<=T)best=e;else break}
  if(!best)return null;cuts.push(best);st=best}
 return Math.max(...build(cuts))<=T?cuts:null}
let f=8.6,cuts;for(;f>=6.5;f-=.05){M.style.fontSize=f+'pt';if(cuts=pack(H))break}
if(!cuts)throw new Error('does not fit');
for(let T=H-4;T>H*.8;T-=4){const c=pack(T);if(!c)break;cuts=c}
const h=build(cuts);document.body.dataset.fit=f.toFixed(2)+' cols '+h.map(Math.round).join()+' of '+H;
</script></html>"""


def fail(msg):
    sys.exit(f"categories-pdf: {msg}")


def read_outline(text):
    """Return [(depth, name, summary)] from the Personal Categories outline."""
    parts = text.split("\n## Personal Categories\n")
    if len(parts) != 2:
        fail("categories.md has no single '## Personal Categories' section")
    rows = []
    for line in re.split(r"\n##+ ", parts[1])[0].split("\n"):
        if not line.strip():
            continue
        m = re.fullmatch(r"( *)(1\.|-) \*\*\[(.+?)\]\(#.+?\)\*\* — (.+)", line)
        if not m:
            if rows or re.match(r"\s*(\d+\.|[-*]) ", line):
                fail(f"cannot parse outline line: {line}")
            continue  # the section's introduction
        indent, marker, name, summary = m.groups()
        depth = len(indent) // 4
        if (len(indent) % 4 or (depth == 0) != (marker == "1.")
                or depth > (rows[-1][0] + 1 if rows else 0)):
            fail(f"unexpected nesting: {line}")
        if "](" in summary or "`" in summary or "**" in summary:
            fail(f"Markdown inside a summary: {line}")
        rows.append((depth, name, summary))
    if not rows:
        fail("the outline is empty")
    return rows


def git(*args):
    r = subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True)
    if r.returncode:
        fail(f"git {args[0]} failed: {r.stderr.strip()}")
    return r.stdout


def last_changed(text):
    """Return the ISO date the outline last changed, today if not yet committed."""
    def outline(t):
        return re.findall(r"(?m)^ *(?:1\.|-) \*\*\[.*",
                          re.split(r"\n##+ ", t.partition("\n## Personal Categories\n")[2])[0])

    now, changed = outline(text), date.today().isoformat()
    for line in git("log", "--format=%H %cs", "--", SOURCE.name).splitlines():
        commit, day = line.split()
        if outline(git("show", f"{commit}:{SOURCE.name}")) != now:
            break
        changed = day
    return changed


def tree_html(rows):
    out, depth = "", 0
    for i, (d, name, summary) in enumerate(rows):
        name, summary = html.escape(name), html.escape(summary)
        if d == 0:
            out += "</ul>" * depth + ("</section>" if i else "")
            out += f"<section><h2>{name}</h2><p>{summary}</p>"
        else:
            out += "<ul>" * (d - depth) + "</ul>" * (depth - d)
            out += f"<li><b>{name}</b> — {summary}</li>"
        depth = d
    return out + "</ul>" * depth + "</section>"


class Laid(HTMLParser):
    """Read the categories back out of the laid-out page."""

    def __init__(self):
        super().__init__()
        self.items, self.depth, self.cur, self.on = [], 0, None, False

    def handle_starttag(self, tag, attrs):
        self.on = self.on or tag == "main"
        if self.on and tag == "ul":
            self.depth += 1
        if self.on and tag in ("h2", "p", "li"):
            self.cur = [tag, self.depth, ""]

    def handle_endtag(self, tag):
        if tag == "main":
            self.on = False
        if self.on and tag == "ul":
            self.depth -= 1
        if self.cur and tag == self.cur[0]:
            self.items.append(self.cur)
            self.cur = None

    def handle_data(self, data):
        if self.cur:
            self.cur[2] += data

    def rows(self):
        rows = []
        for tag, depth, text in self.items:
            if tag == "li":
                rows.append((depth, *text.split(" — ", 1)))
            elif tag == "h2" and not text.endswith(" continued"):
                rows.append((0, text, ""))
            elif tag == "p":
                rows[-1] = (0, rows[-1][1], text)
        return rows


def main():
    if len(sys.argv) > 2 or sys.argv[1:2] in (["-h"], ["--help"]):
        sys.exit(__doc__)
    out = Path(sys.argv[1]).expanduser() if len(sys.argv) == 2 else DEFAULT_OUT
    if not Path(CHROME).exists():
        fail(f"Google Chrome not found at {CHROME}; set CHROME")
    text = SOURCE.read_text(encoding="utf-8")
    rows, changed = read_outline(text), last_changed(text)
    areas = sum(d == 0 for d, _, _ in rows)
    count = NUMBERS[areas] if areas < len(NUMBERS) else str(areas)

    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        page, pdf = Path(tmp, "page.html"), Path(tmp, "page.pdf")
        page.write_text(PAGE.replace("@@TREE@@", tree_html(rows))
                        .replace("@@COUNT@@", count)
                        .replace("@@DATE@@", changed), encoding="utf-8")

        def chrome(*args):
            return subprocess.run(
                [CHROME, "--headless", "--disable-gpu", f"--user-data-dir={tmp}/profile",
                 "--virtual-time-budget=20000", *args, page.as_uri()],
                capture_output=True, text=True, timeout=120).stdout

        dom = chrome("--dump-dom")
        fit = re.search(r'data-fit="([\d.]+) ', dom)
        if not fit:
            fail("the tree does not fit on one page at 6.5 points")
        laid = Laid()
        laid.feed(dom)
        if laid.rows() != rows:
            fail("the laid-out page does not match the outline")
        chrome("--no-pdf-header-footer", f"--print-to-pdf={pdf}")
        if not pdf.exists():
            fail("Chrome wrote no PDF")
        pages = len(re.findall(rb"/Type\s*/Page\b", pdf.read_bytes()))
        if pages != 1:
            fail(f"expected one page, got {pages}")
        # Chrome stamps the time of printing; use the categories' date instead, so
        # that printing unchanged categories again gives the same file.
        stamp = f"D:{changed.replace('-', '')}000000".encode()
        pdf.write_bytes(re.sub(rb"D:\d{14}", stamp, pdf.read_bytes()))
        shutil.copyfile(pdf, out)
    print(f"{out}: {len(rows)} categories in {areas} areas, one page, {fit[1]}pt, dated {changed}")


if __name__ == "__main__":
    main()

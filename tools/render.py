"""Export source/index.html to an A4 PDF with Chromium, and report layout overflow.

Usage:
  pip install playwright
  playwright install chromium
  python tools/render.py source/index.html out.pdf

Prints {"issues": [...], "pages": N}. An empty issue list means no element runs past its page,
no box clips its content, and nothing touches the page footer.
"""
import json
import os
import sys

from playwright.sync_api import sync_playwright

src, out = os.path.abspath(sys.argv[1]), sys.argv[2]

CHECK = """() => {
  const out = []; const pages = [...document.querySelectorAll('.page')];
  pages.forEach((pgEl, i) => {
    const pr = pgEl.getBoundingClientRect();
    pgEl.querySelectorAll('*').forEach(el => {
      const r = el.getBoundingClientRect(); if (!r.width || !r.height) return;
      if (r.bottom > pr.bottom + 0.5 || r.right > pr.right + 0.5)
        out.push({page: i + 1, tag: el.tagName, cls: el.className, txt: (el.innerText || '').slice(0, 30),
                  over: [Math.round(r.right - pr.right), Math.round(r.bottom - pr.bottom)]});
      if (el.scrollHeight > el.clientHeight + 2 && getComputedStyle(el).overflow !== 'visible'
          && el.children.length && !el.classList.contains('page'))
        out.push({page: i + 1, clip: el.className, sh: el.scrollHeight, ch: el.clientHeight});
    });
    const f = pgEl.querySelector(':scope > .pf, :scope .pf');
    if (f) {
      const ft = f.getBoundingClientRect().top;
      [...pgEl.querySelectorAll(':scope > *:not(.pf):not(.photo):not(.lower):not(.band)')].forEach(c => {
        const r = c.getBoundingClientRect();
        if (r.bottom > ft - 1 && r.top < ft) out.push({page: i + 1, footerHit: c.className, by: Math.round(r.bottom - ft)});
      });
    }
  });
  return {issues: out.slice(0, 80), pages: pages.length};
}"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto('file://' + src, wait_until='networkidle')
    pg.evaluate('document.fonts.ready')
    print(json.dumps(pg.evaluate(CHECK), ensure_ascii=False, indent=0))
    pg.pdf(path=out, prefer_css_page_size=True, print_background=True)
    b.close()

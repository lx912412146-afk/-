import sys, asyncio, json
from playwright.sync_api import sync_playwright
src, out = sys.argv[1], sys.argv[2]
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto('file://' + src, wait_until='networkidle')
    pg.evaluate("document.fonts.ready")
    # overflow check: any element whose box extends past its page, or text clipped
    res = pg.evaluate("""() => {
      const out=[]; const pages=[...document.querySelectorAll('.page')];
      pages.forEach((pgEl,i)=>{
        const pr=pgEl.getBoundingClientRect();
        pgEl.querySelectorAll('*').forEach(el=>{
          const r=el.getBoundingClientRect(); if(!r.width||!r.height) return;
          if(r.bottom>pr.bottom+0.5||r.right>pr.right+0.5) out.push({page:i+1,tag:el.tagName,cls:el.className,txt:(el.innerText||'').slice(0,30),over:[Math.round(r.right-pr.right),Math.round(r.bottom-pr.bottom)]});
          if(el.scrollHeight>el.clientHeight+2 && getComputedStyle(el).overflow!=='visible' && el.children.length && !el.classList.contains('page')) out.push({page:i+1,clip:el.className,sh:el.scrollHeight,ch:el.clientHeight});
        });
        // footer collision: content bottom vs footer top
        const f=pgEl.querySelector(':scope > .pf, :scope .pf'); if(f){const ft=f.getBoundingClientRect().top;
          [...pgEl.querySelectorAll(':scope > *:not(.pf):not(.photo):not(.lower):not(.band)')].forEach(c=>{const r=c.getBoundingClientRect(); if(r.bottom>ft-1 && r.top<ft) out.push({page:i+1,footerHit:c.className,by:Math.round(r.bottom-ft)})});}
      });
      const fonts=[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family);
      return {issues:out.slice(0,80), pages:pages.length};
    }""")
    print(json.dumps(res, ensure_ascii=False, indent=0))
    pg.pdf(path=out, prefer_css_page_size=True, print_background=True)
    b.close()

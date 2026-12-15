import sys
from playwright.sync_api import sync_playwright
EXE="/home/kushal/.cache/ms-playwright/chromium-1259/chrome-linux-arm64/chrome"
SECS=["#top","#manifesto","#services","#software","#firmware","#hardware","#ai-setups","#ai-video","#principle","#how","#plans","#about","#faq","#contact"]
tag=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=EXE,args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    for th in ["dark"]:
        ctx=b.new_context(viewport={"width":390,"height":844},device_scale_factor=1.5,is_mobile=True,has_touch=True,user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        ctx.add_init_script(f"localStorage.setItem('rel-pal','midnight');localStorage.setItem('ks-theme','{th}')")
        pg=ctx.new_page();errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        pg.goto("http://localhost:8080/");pg.wait_for_timeout(3000)
        ov=pg.evaluate("document.documentElement.scrollWidth>innerWidth")
        print(th,"horizontal overflow:",ov,"cls",pg.evaluate("document.body.className"))
        for s in SECS:
            pg.evaluate(f"(()=>{{const e=document.querySelector('{s}');if(!e)return;const r=e.getBoundingClientRect();window.scrollTo(0,scrollY+r.top-(s=>0)(0)-0)}})()")
            last=-1;st=0
            for _ in range(30):
                y=pg.evaluate("Math.round(scrollY)");st=st+1 if y==last else 0;last=y
                if st>=3:break
                pg.wait_for_timeout(400)
            lf=-9;ok=0
            for _ in range(60):
                f=pg.evaluate("window.__dbg?window.__dbg[0]:0")
                ok=ok+1 if abs(f-lf)<0.004 else 0;lf=f
                if ok>=3:break
                pg.wait_for_timeout(700)
            pg.screenshot(path=f"/tmp/rel-phone-{tag}-{th}-{s[1:]}.png")
        print(errs)
        ctx.close()
    b.close()

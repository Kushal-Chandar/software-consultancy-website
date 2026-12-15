"""Rough speed probe: long main-thread tasks and frame time while loading and scrolling.
Software 3D makes absolute numbers pessimistic. Use it to compare before and after.
Run: uv run --with playwright python tests/perf-probe.py [label]   (local server on :8080)"""
import sys, json
from playwright.sync_api import sync_playwright
EXE="/home/kushal/.cache/ms-playwright/chromium-1259/chrome-linux-arm64/chrome"
label=sys.argv[1] if len(sys.argv)>1 else ""
JS="""()=>{window.__lt=[];window.__fr=[];try{new PerformanceObserver(l=>{for(const e of l.getEntries())window.__lt.push(e.duration)}).observe({type:'longtask',buffered:true})}catch(e){}
let p=performance.now();(function f(n){window.__fr.push(n-p);p=n;requestAnimationFrame(f)})(p)}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=EXE,args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    for name,kw,thr in [("phone x4",dict(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True),4),("desktop x1",dict(viewport={"width":1440,"height":900}),1)]:
        c=b.new_context(**kw);pg=c.new_page();cdp=c.new_cdp_session(pg);cdp.send("Emulation.setCPUThrottlingRate",{"rate":thr})
        pg.add_init_script("("+JS+")()")
        pg.goto("http://localhost:8080/",wait_until="load")
        pg.wait_for_timeout(9000)
        for f in (0.2,0.5,0.8):
            pg.evaluate(f"window.scrollTo(0,document.documentElement.scrollHeight*{f})");pg.wait_for_timeout(3500)
        r=pg.evaluate("""()=>{const l=window.__lt,f=window.__fr.slice(5).sort((a,b)=>a-b);const m=(a)=>a.length?a[Math.floor(a.length/2)]:0;
          return {longtasks:l.length,longMs:Math.round(l.reduce((a,b)=>a+b,0)),worst:Math.round(Math.max(0,...l)),frames:f.length,medFrameMs:Math.round(m(f)),p90FrameMs:Math.round(f[Math.floor(f.length*.9)]||0),cls:document.body.className}}""")
        print(label,name,json.dumps(r));c.close()
    b.close()

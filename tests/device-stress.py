from playwright.sync_api import sync_playwright
EXE="/home/kushal/.cache/ms-playwright/chromium-1259/chrome-linux-arm64/chrome"
LIM="""(()=>{for(const C of [WebGLRenderingContext,WebGL2RenderingContext]){const g=C.prototype.getParameter;C.prototype.getParameter=function(p){if(p===this.MAX_TEXTURE_SIZE||p===this.MAX_RENDERBUFFER_SIZE)return %d;return g.call(this,p)}}})()"""
NOGL="""(()=>{const o=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){if(/webgl/.test(t))return null;return o.call(this,t,...a)}})()"""
ERR="""(()=>{for(const C of [WebGLRenderingContext,WebGL2RenderingContext]){C.prototype.getError=function(){return 1282}}})()"""
cases=[("normal",None,1440,900,1),("max2048-4k-dpr3",LIM%2048,3840,2160,3),("max4096-huge",LIM%4096,5120,2880,2),("tiny-320",None,320,568,3),("zero-ish",None,100,100,1),("no-webgl",NOGL,1440,900,1),("gpu-errors",ERR,1440,900,1)]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=EXE,args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    for n,js,w,h,dpr in cases:
        ctx=b.new_context(viewport={"width":w,"height":h},device_scale_factor=dpr)
        if js: ctx.add_init_script(js)
        pg=ctx.new_page();logs=[]
        pg.on("console",lambda m:logs.append(m.text) if m.type in("error","warning") and "favicon" not in m.text and "404" not in m.text else None)
        pg.on("pageerror",lambda e:logs.append("PAGEERROR "+str(e)))
        pg.goto("http://localhost:8080/");pg.wait_for_timeout(5000)
        st=pg.evaluate("()=>({cls:document.body.className,ready:!!window.__glReady})")
        print(n,st,len(logs),logs[:2]);pg.screenshot(path=f"/tmp/rel-stress-{n}.png");ctx.close()
    b.close()

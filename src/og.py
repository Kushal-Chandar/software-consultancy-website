# Draws og.png, the 1200x630 picture shown when the site link is shared. Run: python3 src/og.py og.png
import sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1200,630; S=2
img=Image.new('RGB',(W*S,H*S),'#08060d')
def glow(cx,cy,r,col,a):
    g=Image.new('L',(W*S,H*S),0);d=ImageDraw.Draw(g);d.ellipse([(cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S],fill=int(255*a))
    g=g.filter(ImageFilter.GaussianBlur(r*S*0.45));img.paste(Image.new('RGB',img.size,col),(0,0),g)
glow(1060,40,420,'#5a3aa8',0.55); glow(80,650,380,'#46307f',0.45); glow(900,420,260,'#ff7a33',0.16)
d=ImageDraw.Draw(img)
# signal lines rising in one step (dotted), echoing the opening animation
random.seed(3)
for i in range(16):
    y0=470-i*9; y1=y0-170; x0=640+i*6; xa=840+i*4; xb=900+i*4; x1=1180
    def yat(x):
        if x<xa: return y0
        if x>xb: return y1
        t=(x-xa)/(xb-xa); t=t*t*(3-2*t); return y0+(y1-y0)*t
    for x in range(x0,x1,7):
        a=min(1,(x-x0)/120)*min(1,(x1-x)/90)*(0.35+0.65*(1-i/16))
        y=yat(x); c=(int(255*a*0.95+8*(1-a)),int(122*a+6*(1-a)),int(51*a+13*(1-a))) if i<2 else (int(159*a*0.8+8),int(176*a*0.8+6),int(255*a*0.8+13))
        r=1.6 if i<2 else 1.2
        d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=c)
# logo tile
tx,ty,ts=80,92,96
d.rounded_rectangle([tx*S,ty*S,(tx+ts)*S,(ty+ts)*S],radius=int(ts*6.5/24*S),fill='#ff7a33')
k=ts/24
pts=[(4.75,16.25),(10.25,16.25),(11.75,7.75),(19.25,7.75)]
d.line([((tx+x*k)*S,(ty+y*k)*S) for x,y in pts],fill='#140a03',width=int(2.2*k*S),joint='curve')
for x,y in (pts[0],pts[-1]):
    rr=1.1*k*S; d.ellipse([(tx+x*k)*S-rr,(ty+y*k)*S-rr,(tx+x*k)*S+rr,(ty+y*k)*S+rr],fill='#140a03')
F=lambda n,s:ImageFont.truetype('/usr/share/fonts/opentype/inter/'+n,s*S)
d.text((80*S,250*S),'Rising Edge Labs',font=F('InterDisplay-SemiBold.otf',76),fill='#efedf5')
d.text((82*S,352*S),'Apps, devices and AI, built properly.',font=F('Inter-Regular.otf',34),fill='#c9c4d6')
d.text((82*S,404*S),'Software · Firmware · Hardware · AI setups · AI video',font=F('Inter-Medium.otf',22),fill='#a19cb0')
mono=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',18*S)
d.text((82*S,538*S),'PRE-AI PRINCIPLES.  POST-AI SPEED.',font=mono,fill='#ff9a5e')
img=img.resize((W,H),Image.LANCZOS); img.save(sys.argv[1],optimize=True)

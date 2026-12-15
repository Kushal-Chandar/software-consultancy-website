# Draws logo.png (512x512), used as the app icon and the logo in structured data. Run: python3 src/logo.py logo.png
import sys
from PIL import Image, ImageDraw
N=512; S=4; k=N*S/24
img=Image.new('RGBA',(N*S,N*S),(0,0,0,0)); d=ImageDraw.Draw(img)
d.rounded_rectangle([0,0,N*S-1,N*S-1],radius=int(6.5*k),fill='#ff7a33')
pts=[(4.75,16.25),(10.25,16.25),(11.75,7.75),(19.25,7.75)]
d.line([(x*k,y*k) for x,y in pts],fill='#140a03',width=int(2.2*k),joint='curve')
for x,y in (pts[0],pts[-1]):
    r=1.1*k; d.ellipse([x*k-r,y*k-r,x*k+r,y*k+r],fill='#140a03')
img.resize((N,N),Image.LANCZOS).save(sys.argv[1] if len(sys.argv)>1 else 'logo.png',optimize=True)

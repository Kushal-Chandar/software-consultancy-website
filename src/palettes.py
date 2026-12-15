K=['bg','bg2','ink','mute','solid','cool','acc','accink','onacc','pbase','c-sw','c-fw','c-hw','c-ai','c-vid']
# name -> (label, blurb, swatchA, swatchB, dark, light)
P={
 # The one theme, picked Dec 15. Earlier palettes are in git history (commit 6e3c03e and before).
 'ember':('Ember','Cool blue and ember orange with dark purple','#4a45b8','#ff7a33',
  ['#08060d', '#100c18', '#efedf5', '#a19cb0', '#130f1d', '#9fb0ff', '#ff7a33', '#ff9a5e', '#140a03', '#ebe7f6', '#8fa8ff', '#ffb15e', '#5fe3bd', '#b18cff', '#ff7f9e'],
  ['#f3f1f5', '#eae6f0', '#15111d', '#5a5566', '#fcfbfd', '#4a45b8', '#c9440f', '#a8360a', '#ffffff', '#2e2563', '#4a55c8', '#c0600f', '#0f7f60', '#6a3fd0', '#c3315f']),
}
CURRENT=['ember']
EARLIER=[]
ORDER=CURRENT+EARLIER
def css():
  out=['/* ---------- palettes: pick one live from the swatch button in the header ---------- */',
  ':root{color-scheme:light;--card:color-mix(in srgb,var(--solid) 78%,transparent);--line:color-mix(in srgb,var(--ink) 10%,transparent);--line2:color-mix(in srgb,var(--ink) 18%,transparent);',
  '--panel:color-mix(in srgb,var(--bg) 88%,transparent);--nav:color-mix(in srgb,var(--bg) 74%,transparent);--shadow:0 30px 60px -34px rgba(20,22,26,.28);--grain:.03}',
  ':root[data-theme=dark]{color-scheme:dark;--card:color-mix(in srgb,var(--solid) 70%,transparent);--shadow:0 30px 60px -30px rgba(0,0,0,.9);--grain:.045}']
  for i,k in enumerate(ORDER):
    lab,bl,a,b,d,l=P[k]
    sel_l=(':root,:root[data-pal=%s]'%k) if i==0 else ':root[data-pal=%s]'%k
    sel_d=(':root[data-theme=dark],:root[data-theme=dark][data-pal=%s]'%k) if i==0 else ':root[data-theme=dark][data-pal=%s]'%k
    out.append(sel_l+'{'+';'.join('--%s:%s'%(x,y) for x,y in zip(K,l))+'}')
    out.append(sel_d+'{'+';'.join('--%s:%s'%(x,y) for x,y in zip(K,d))+'}')
  return '\n'.join(out)
def menu():
  return '\n'.join('   <button type="button" role="menuitemradio" aria-checked="false" data-p="%s"><i style="--a:%s;--b:%s"></i>%s<small>%s</small></button>'%(k,P[k][2],P[k][3],P[k][0],P[k][1]) for k in ORDER)

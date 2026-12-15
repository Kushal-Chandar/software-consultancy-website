K=['bg','bg2','ink','mute','solid','cool','acc','accink','onacc','pbase','c-sw','c-fw','c-hw','c-ai','c-vid']
# name -> (label, blurb, swatchA, swatchB, dark, light)
P={
 'midnight':('Midnight','Navy and champagne gold','#1b2a4a','#e2b86b',
  ['#060a14','#0b1120','#edf0f7','#94a0b8','#0d1424','#a9bdf0','#e2b86b','#f0cf8f','#1a1203','#eef2fb','#b9c9f2','#93b0f2','#d5dcec','#e2b86b','#f0d6a8'],
  ['#f5f3ee','#ebe7df','#0c1222','#555e70','#fdfcf9','#1e3a8a','#a16207','#854d0e','#ffffff','#0f1a33','#1e3a8a','#1d4ed8','#334155','#a16207','#92400e']),
 'cobalt':('Cobalt','Ink and electric blue','#0b1020','#4f7cff',
  ['#04060c','#090d18','#eef2fa','#8d97ab','#0b1020','#cfd9ee','#4f7cff','#8aa6ff','#ffffff','#eaf0ff','#9db3ff','#4f7cff','#cfd9ee','#6ea8ff','#bccaff'],
  ['#f4f6fa','#e8ecf3','#0a0f1c','#525b6e','#ffffff','#1e293b','#1d4ed8','#1e40af','#ffffff','#0b1224','#1d4ed8','#2563eb','#334155','#1e40af','#3b5bdb']),
 'carbon':('Carbon','Graphite and copper','#2a2a2c','#e0814a',
  ['#0a0a0b','#121214','#f0eeea','#9b9893','#151517','#d8d4cc','#e0814a','#f0a376','#1a0b02','#f3f0ea','#e4e0d8','#e8b48f','#e0814a','#c9a27e','#f2c7a5'],
  ['#f3f2ef','#e8e6e1','#111111','#5c5a56','#fbfaf8','#262626','#b45309','#92400e','#ffffff','#141414','#262626','#9a3412','#b45309','#57534e','#c2410c']),
 'evergreen':('Evergreen','Forest green and brass','#123524','#d4b56a',
  ['#050d0a','#0a1511','#ecf3ee','#90a399','#0c1913','#a7d7bd','#d4b56a','#e6cc8d','#171003','#eaf5ee','#b5ddc6','#7cc49c','#d4b56a','#c5dccd','#e8d7a6'],
  ['#f2f4f0','#e6eae3','#0b1711','#4f5f56','#fbfcfa','#14532d','#8a6a12','#6f540c','#ffffff','#0d1d14','#14532d','#166534','#8a6a12','#3f6212','#713f12']),
 'slate':('Slate','Slate grey and teal','#1e2d3a','#2cc9b0',
  ['#080c10','#0e141a','#eaeff3','#8f9ba6','#111921','#c3ced8','#2cc9b0','#6ee0cc','#021512','#edf3f6','#d0d9e1','#2cc9b0','#8fd8ca','#6aa9c9','#b6e7df'],
  ['#f2f5f6','#e6ebed','#0c1419','#52606a','#fcfdfd','#1e2d3a','#0f766e','#115e59','#ffffff','#0f1a22','#1e2d3a','#0f766e','#115e59','#0e5a7a','#2f5d57']),
 'indigo':('Indigo','Deep indigo and silver','#1e1b4b','#8b93ff',
  ['#070817','#0d0f24','#eeeffa','#9698b8','#10122a','#c9cde8','#8b93ff','#b3b8ff','#0a0b24','#eef0ff','#d3d6f0','#a5abff','#8b93ff','#b8a6f0','#dfe2f7'],
  ['#f4f4fa','#e9e9f3','#0d0e24','#575a78','#fdfdff','#1e1b4b','#4338ca','#3730a3','#ffffff','#12133a','#1e1b4b','#3730a3','#4338ca','#5b21b6','#475569']),
 'bordeaux':('Bordeaux','Wine red and ivory','#3b1f27','#d0505f',
  ['#0c0708','#150c0e','#f3ece9','#a6979a','#190f12','#eadbd2','#d0505f','#e8848f','#ffffff','#f6eeea','#eadbd2','#e3a6a3','#d0505f','#c98f74','#f0c9b8'],
  ['#f6f2ef','#ece5e1','#1a0c10','#6a5a5e','#fdfbfa','#3b1f27','#9f1239','#881337','#ffffff','#200e14','#3b1f27','#7f1d1d','#9f1239','#7c2d12','#9a3412']),
 'mono':('Monochrome','Black, white and grey','#111111','#f2f2f2',
  ['#070707','#0f0f0f','#f2f2f2','#9a9a9a','#121212','#bdbdbd','#ffffff','#ffffff','#0a0a0a','#f5f5f5','#e5e5e5','#cfcfcf','#b8b8b8','#ffffff','#d9d9d9'],
  ['#f7f7f6','#ececeb','#0a0a0a','#5f5f5f','#ffffff','#404040','#0a0a0a','#0a0a0a','#ffffff','#111111','#262626','#404040','#525252','#0a0a0a','#737373']),
}
ORDER=['midnight','cobalt','carbon','evergreen','slate','indigo','bordeaux','mono']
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

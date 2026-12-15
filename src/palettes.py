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
 'aurora':('Aurora','Mint and violet, round 6','#5eead4','#a78bfa',
  ['#03080a', '#08100f', '#ecf6f4', '#8fa3a0', '#0a1413', '#5eead4', '#a78bfa', '#c4b5fd', '#0b0618', '#e6fbf7', '#67e8f9', '#5eead4', '#bef264', '#a78bfa', '#f0abfc'],
  ['#f2f5f3', '#e7ece9', '#0a1514', '#52615e', '#fbfdfc', '#0f766e', '#6d28d9', '#5b21b6', '#ffffff', '#0d1a18', '#0e7490', '#0f766e', '#4d7c0f', '#6d28d9', '#a21caf']),
 'graphite':('Graphite','Warm white and lime, round 6','#e8e4d8','#c8f542',
  ['#0a0a0a', '#111111', '#f1efe8', '#9a978f', '#141414', '#e8e4d8', '#c8f542', '#d9fb6e', '#0d1200', '#f4f1e8', '#e8e4d8', '#f5e7a1', '#c8f542', '#d6d3ff', '#ffc9b8'],
  ['#f0eee8', '#e6e3db', '#0d0d0c', '#5d5b55', '#faf9f6', '#1c1c1a', '#4d7c0f', '#3f6212', '#ffffff', '#121211', '#262624', '#8a6d00', '#4d7c0f', '#4338ca', '#b4381f']),
 'ultraviolet':('Ultraviolet','Indigo and magenta, round 6','#8b7cff','#ff4fd8',
  ['#06040d', '#0d0918', '#f1eefb', '#a29cb8', '#110c1f', '#8b7cff', '#ff4fd8', '#ff8ae6', '#1a0214', '#ece8ff', '#8b7cff', '#c084fc', '#67e8f9', '#ff4fd8', '#fb7185'],
  ['#f5f3fa', '#ebe7f4', '#110d1c', '#5e5873', '#fdfcff', '#4f3fd6', '#be1f8f', '#9d1774', '#ffffff', '#150f27', '#4f3fd6', '#7e22ce', '#0e7490', '#be1f8f', '#be123c']),
 'glacier':('Glacier','Ice and electric blue, round 6','#d4ecff','#38bdf8',
  ['#02060b', '#07101a', '#eaf4fb', '#8ea2b3', '#0a1622', '#d4ecff', '#38bdf8', '#7dd3fc', '#01121c', '#eef7ff', '#7dd3fc', '#a5f3fc', '#99f6e4', '#c7d2fe', '#e0f2fe'],
  ['#f1f5f8', '#e5ecf1', '#0a1622', '#50606e', '#fbfdfe', '#0f2a44', '#0369a1', '#075985', '#ffffff', '#0b1a2a', '#0369a1', '#0e7490', '#0f766e', '#4338ca', '#334155']),
 'ember':('Ember','Cool blue and ember orange with dark purple, round 4','#4a45b8','#ff7a33',
  ['#08060d', '#100c18', '#efedf5', '#a19cb0', '#130f1d', '#9fb0ff', '#ff7a33', '#ff9a5e', '#140a03', '#ebe7f6', '#8fa8ff', '#ffb15e', '#5fe3bd', '#b18cff', '#ff7f9e'],
  ['#f2f0f3', '#e9e5ee', '#120f18', '#5c5866', '#fbfafc', '#4a45b8', '#c9440f', '#a8360a', '#ffffff', '#17121f', '#3d55c4', '#b95a0c', '#0d8460', '#6a3fd0', '#c3315f']),
 'workshop':('Workshop','Grey and safety orange, the very first design','#2a2c30','#ff4f00',
  ['#131416','#1b1d20','#ededef','#a3a6ad','#1b1d20','#c3c7cd','#ff4f00','#ff7a3d','#160800','#eeeef0','#c3c7cd','#ff7a3d','#a9adb4','#ff4f00','#ffb08a'],
  ['#e9eaec','#dfe0e3','#0d0e10','#4a4d54','#ffffff','#2a2c30','#d94400','#c23a00','#ffffff','#101112','#2a2c30','#c23a00','#4a4d54','#d94400','#8a8e95']),
 'kiln':('Kiln','Warm paper, near black and orange, round 3','#06080c','#ff6a2b',
  ['#06080c','#10131a','#e9edf3','#9aa1ad','#10131a','#8fb8ff','#ff6a2b','#ff8a52','#160700','#e8eef8','#7cc4ff','#ffb066','#4fe0b0','#a58bff','#ff7aa8'],
  ['#f3f1ec','#e9e6de','#111317','#565a63','#ffffff','#3a5a9a','#e0531f','#b93d0e','#ffffff','#1b2230','#2b6fb0','#b4570f','#13875f','#6a4ad0','#c43d73']),
}
CURRENT=['midnight','cobalt','carbon','evergreen','slate','indigo','bordeaux','mono']
EARLIER=['workshop','kiln','ember','aurora','graphite','ultraviolet','glacier']  # earlier rounds, oldest first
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

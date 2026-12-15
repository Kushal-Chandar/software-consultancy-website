"""Build ../index.html from the parts in this folder.

Run from anywhere:  python3 src/build.py
The site is a single HTML file on purpose (it loads instantly and is easy to host).
Edit the parts here, then rebuild. Or edit index.html directly if you prefer,
and stop using this script.
"""
import os
from palettes import P, ORDER, css

here = os.path.dirname(os.path.abspath(__file__))
def read(name):
    with open(os.path.join(here, name), encoding='utf-8') as f:
        return f.read()

from palettes import CURRENT, EARLIER
def sw(k):
    return ('  <button type="button" role="radio" aria-checked="false" aria-label="%s" title="%s: %s" data-p="%s" style="--a:%s;--b:%s"></button>'
            % (P[k][0], P[k][0], P[k][1], k, P[k][2], P[k][3]))
swatches = ('\n'.join(sw(k) for k in CURRENT)
            + '\n  <span class="swl" aria-hidden="true">From earlier rounds</span>\n'
            + '\n'.join(sw(k) for k in EARLIER))
lenis = '<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js" integrity="sha384-B2WBjDzEjJpYvhmi2UyEn7rektqkf5suS6sNoyyrf0EBAwBHdkiXxIlU0V5Ru2ed" crossorigin="anonymous" async onload="window.__lenisReady&&window.__lenisReady()"></script>\n'

out = (read('head.html') + read('boot.html') + read('preload.html')
       + '<style>\n' + css() + '\n' + read('style.css') + '</style>\n'
       + '</head>\n' + read('body.html').replace('%%SWATCHES%%', swatches)
       + lenis + read('ui.html') + read('gl.html') + '\n</body>\n</html>\n')

dest = os.path.join(here, '..', 'index.html')
with open(dest, 'w', encoding='utf-8') as f:
    f.write(out)
print('wrote', os.path.normpath(dest), len(out), 'bytes')

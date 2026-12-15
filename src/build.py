"""Build ../index.html from the parts in this folder.

Run from anywhere:  python3 src/build.py
The site is a single HTML file on purpose (it loads instantly and is easy to host).
Edit the parts here, then rebuild. Or edit index.html directly if you prefer,
and stop using this script.
"""
import os, json, re, html
from palettes import P, ORDER, css

here = os.path.dirname(os.path.abspath(__file__))
def read(name):
    with open(os.path.join(here, name), encoding='utf-8') as f:
        return f.read()

lenis = '<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js" integrity="sha384-B2WBjDzEjJpYvhmi2UyEn7rektqkf5suS6sNoyyrf0EBAwBHdkiXxIlU0V5Ru2ed" crossorigin="anonymous" async onload="window.__lenisReady&&window.__lenisReady()"></script>\n'

out = (read('head.html') + read('boot.html') + read('preload.html')
       + '<style>\n' + css() + '\n' + read('style.css') + '</style>\n'
       + '</head>\n' + read('body.html')
       + lenis + read('ui.html') + read('gl.html') + '\n</body>\n</html>\n')

# ---- real-world details from site.json. Empty values are left off the page. ----
with open(os.path.join(here, 'site.json'), encoding='utf-8') as f:
    S = json.load(f)
url = (S.get('url') or '').strip()
if not url.endswith('/'):
    url += '/'
esc = lambda v: html.escape(v, quote=True)
def link(v):
    v = (v or '').strip()
    return v if v.startswith('https://') else ''
email = (S.get('email') or '').strip()
if email and not re.fullmatch(r'[^@\s<>"]+@[^@\s<>"]+\.[^@\s<>"]+', email):
    raise SystemExit('site.json: email does not look like an address: ' + email)
wa = re.sub(r'\D', '', S.get('whatsapp') or '')
cal, li, gh, photo = link(S.get('calendar')), link(S.get('linkedin')), link(S.get('github')), (S.get('photo') or '').strip()
endpoint = link(S.get('form_endpoint'))
launch = bool(S.get('launch'))

rows = []
if email: rows.append('<div><span>Email</span><a href="mailto:%s">%s</a></div>' % (esc(email), esc(email)))
if wa: rows.append('<div><span>WhatsApp</span><a href="https://wa.me/%s" rel="noopener" target="_blank">+%s</a></div>' % (wa, wa))
if cal: rows.append('<div><span>Calendar</span><a href="%s" rel="noopener" target="_blank">Pick a time</a></div>' % esc(cal))
direct = ('   <div class="direct rv">\n    ' + '\n    '.join(rows) + '\n   </div>\n') if rows else ''
if endpoint: note = '<p class="note">We reply by email, usually within a working day.</p>'
elif email: note = '<p class="note">Send opens your mail app with your request filled in.</p>'
else: note = '<p class="note">Preview only. This form isn\'t connected yet, so nothing gets sent.</p>'
social = ''.join('<a href="%s" rel="noopener" target="_blank">%s</a>' % (esc(u), n) for n, u in (('LinkedIn', li), ('GitHub', gh)) if u)
if photo:
    ph = '<div class="photo rv"><img src="%s" alt="Kushal, founder of Rising Edge Labs" loading="lazy" decoding="async"></div>' % esc(photo)
else:
    ph = ('<div class="photo mark-tile rv" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x=".75" y=".75" width="22.5" height="22.5" rx="6.5" fill="currentColor"/>'
          '<path d="M4.75 16.25h5.5l1.5-8.5h7.5" fill="none" stroke="var(--onacc)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')
prices = S.get('prices') or {}
def price(k):
    v = (prices.get(k) or '').strip()
    return '<span>%s</span>' % esc(v) if v else '<span class="ask">Price on request</span>'
robots = '' if launch else '<meta name="robots" content="noindex, nofollow">\n'
T = {'{{URL}}': esc(url), '{{ROBOTS}}': robots, '{{DIRECT}}': direct, '{{FORM_NOTE}}': note, '{{SOCIAL}}': social, '{{PHOTO}}': ph,
     '{{FORM_ENDPOINT}}': json.dumps(endpoint), '{{CONTACT_EMAIL}}': json.dumps(email)}
for k in ('consultation', 'review', 'build', 'ai'):
    T['{{PRICE:%s}}' % k] = price(k)
for k, v in T.items():
    out = out.replace(k, v)
left = re.findall(r'\{\{[A-Z_:a-z]+\}\}', out)
if left:
    raise SystemExit('build: unfilled ' + ', '.join(sorted(set(left))))

root_dir = os.path.join(here, '..')
with open(os.path.join(root_dir, 'robots.txt'), 'w') as f:
    f.write('User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n' % url if launch else 'User-agent: *\nDisallow: /\n')
smap = os.path.join(root_dir, 'sitemap.xml')
if launch:
    with open(smap, 'w') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>%s</loc></url></urlset>\n' % esc(url))
elif os.path.exists(smap):
    os.remove(smap)

with open(os.path.join(root_dir, '404.html'), 'w', encoding='utf-8') as f:
    f.write(read('404.html').replace('{{URL}}', esc(url)))

dest = os.path.join(here, '..', 'index.html')
with open(dest, 'w', encoding='utf-8') as f:
    f.write(out)
print('wrote', os.path.normpath(dest), len(out), 'bytes')

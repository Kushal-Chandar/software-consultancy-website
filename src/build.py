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

layout = S.get('layout') if S.get('layout') in ('split', 'centred', 'stage', 'editorial') else 'split'
picker = False   # Split is final: no layout switcher for visitors (layout comes from site.json)

# ---- pull the page's own words, so structured data and llms.txt never drift from the page ----
body_src = read('body.html')
def txt(h):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h))).strip()
faq = [(txt(q), txt(a)) for q, a in re.findall(r'<summary>(.*?)<i></i></summary><p>(.*?)</p>', body_src, re.S)]
chapters = [(txt(n)[3:], txt(h), txt(l)) for n, h, l in re.findall(r'<span class="num rv">(.*?)</span>\s*<h2 class="rv">(.*?)</h2>\s*<p class="lead rv">(.*?)</p>', body_src, re.S)]
steps = [(txt(h), txt(q)) for h, q in re.findall(r'<li class="rv"[^>]*><span class="n">\d+</span><h3>(.*?)</h3><p>(.*?)</p></li>', body_src)]
plans = [(txt(h), txt(dd)) for h, dd in re.findall(r'<h3>(.*?)</h3><p class="d">(.*?)</p>', body_src)]
plan_keys = ['consultation', 'review', 'build', 'ai']
hero = txt(re.search(r'<p class="sub[^"]*"[^>]*>(.*?)</p>', body_src, re.S).group(1))
about = txt(re.search(r'<h2 class="rv" style="margin-top:22px">Who you\'ll work with.</h2>\s*<p class="rv">(.*?)</p>', body_src, re.S).group(1))
assert len(faq) >= 4 and len(chapters) == 5 and len(steps) == 4 and len(plans) == 4, (len(faq), len(chapters), len(steps), len(plans))

org = {'@type': ['ProfessionalService', 'Organization'], '@id': url + '#org', 'name': 'Rising Edge Labs', 'url': url,
       'logo': url + 'logo.png', 'image': url + 'og.png', 'slogan': 'Pre-AI principles, post-AI speed',
       'description': 'Rising Edge Labs is a small engineering consultancy that builds apps, device firmware, circuit boards, AI setups and AI product videos. It plans and tests carefully and uses AI to work faster.',
       'founder': {'@type': 'Person', 'name': 'Kushal'},
       'address': {'@type': 'PostalAddress', 'addressCountry': 'IN'}, 'areaServed': 'Worldwide',
       'knowsAbout': ['Software development', 'Web apps', 'Embedded firmware', 'IoT devices', 'Hardware and PCB design', 'AI workflow automation', 'AI assistants', 'AI video production'],
       'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Services', 'itemListElement': [
           {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': n, 'description': h + ' ' + l}} for n, h, l in chapters] + [
           dict({'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': n, 'description': dd}},
                **({'price': prices.get(k).strip()} if (prices.get(k) or '').strip() else {})) for (n, dd), k in zip(plans, plan_keys)]}}
if email: org['email'] = email
same = [u for u in (li, gh) if u]
if same: org['sameAs'] = same
graph = [org,
         {'@type': 'WebSite', '@id': url + '#site', 'url': url, 'name': 'Rising Edge Labs', 'publisher': {'@id': url + '#org'}, 'inLanguage': 'en'},
         {'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}]
jsonld = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/') + '</script>\n'

def price_txt(k):
    v = (prices.get(k) or '').strip()
    return v if v else 'price on request'
contact = []
if email: contact.append('- Email: ' + email)
if wa: contact.append('- WhatsApp: +' + wa)
if cal: contact.append('- Book a time: ' + cal)
contact.append('- Booking form: ' + url + '#contact')
llms = '\n'.join(['# Rising Edge Labs', '',
    '> A small engineering consultancy based in India that works with clients anywhere. It builds apps, device firmware, circuit boards, AI setups and AI product videos. Its line is "Pre-AI principles, post-AI speed": plan and test like engineers always have, and use AI to remove the waiting.', '',
    hero, '', about, '', '## Services', ''] +
    ['- **%s**: %s %s (%s#%s)' % (n, h, l, url, ['software', 'firmware', 'hardware', 'ai-setups', 'ai-video'][i]) for i, (n, h, l) in enumerate(chapters)] +
    ['', '## How a project starts', ''] + ['%d. %s. %s' % (i + 1, h, q) for i, (h, q) in enumerate(steps)] +
    ['', '## Ways to work together', ''] + ['- **%s** (%s): %s' % (n, price_txt(k), dd) for (n, dd), k in zip(plans, plan_keys)] +
    ['', '## Questions people ask', ''] + ['### %s\n%s\n' % (q, a) for q, a in faq] +
    ['## Contact', ''] + contact + ['', 'Full site: ' + url, ''])

robots = ('<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">\n' if launch else '<meta name="robots" content="noindex, nofollow">\n')
T = {'{{URL}}': esc(url), '{{JSONLD}}': jsonld, '{{LAYOUT}}': json.dumps(layout), '{{LAYOUT_PICKER}}': 'true' if picker else 'false', '{{PAL_HIDDEN}}': '' if picker else ' hidden', '{{ROBOTS}}': robots, '{{DIRECT}}': direct, '{{FORM_NOTE}}': note, '{{SOCIAL}}': social, '{{PHOTO}}': ph,
     '{{FORM_ENDPOINT}}': json.dumps(endpoint), '{{CONTACT_EMAIL}}': json.dumps(email)}
for k in ('consultation', 'review', 'build', 'ai'):
    T['{{PRICE:%s}}' % k] = price(k)
for k, v in T.items():
    out = out.replace(k, v)
if launch:   # the preview wording must not ship on the live site
    assert 'Preview website for Rising Edge Labs, a small' in out
    out = out.replace('Preview website for Rising Edge Labs, a small', 'Rising Edge Labs is a small')
left = re.findall(r'\{\{[A-Z_:a-z]+\}\}', out)
if left:
    raise SystemExit('build: unfilled ' + ', '.join(sorted(set(left))))

root_dir = os.path.join(here, '..')
with open(os.path.join(root_dir, 'robots.txt'), 'w') as f:
    if launch:
        bots = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot-Extended', 'Bingbot', 'Googlebot']
        f.write('# Search engines and AI assistants are welcome.\n' + ''.join('User-agent: %s\n' % b for b in bots) + 'Allow: /\n\nUser-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n' % url)
    else:
        f.write('User-agent: *\nDisallow: /\n')
with open(os.path.join(root_dir, 'llms.txt'), 'w', encoding='utf-8') as f:
    f.write(llms)
smap = os.path.join(root_dir, 'sitemap.xml')
if launch:
    with open(smap, 'w') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>%s</loc><lastmod>%s</lastmod></url></urlset>\n' % (esc(url), __import__('datetime').date.today().isoformat()))
elif os.path.exists(smap):
    os.remove(smap)

with open(os.path.join(root_dir, '404.html'), 'w', encoding='utf-8') as f:
    f.write(read('404.html').replace('{{URL}}', esc(url)))

dest = os.path.join(here, '..', 'index.html')
with open(dest, 'w', encoding='utf-8') as f:
    f.write(out)
print('wrote', os.path.normpath(dest), len(out), 'bytes')

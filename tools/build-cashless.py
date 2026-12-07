"""Build the Cashless case study page from the images in assets/projects/cashless.

Run from the site root:  python3 tools/build-cashless.py .
First run copies the Wataniya page as the shell (header, footer, CTA), then the hero
copy, facts and the body between the hero and the "next project" strip are written
from this file, so re-running after new exports simply drops them in.

The images are captures of the real product (Playwright), not mockups. No live links:
the browser bars show labels, not addresses, and the landing page QR code in the
captures points to this case study.
"""
import sys, os, re, glob, html, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from site_projects import next_of

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
SLUG = 'cashless'
P = os.path.join(ROOT, f'assets/projects/{SLUG}')
REL = f'../../assets/projects/{SLUG}'
esc = lambda t: html.escape(t, quote=True)

APP = [('login', 'Sign in'), ('home', 'Naira account'), ('home-usd', 'Dollar account'), ('transfer', 'Send money'),
       ('airtime', 'Airtime & data'), ('bills', 'Pay bills'), ('cards', 'Dollar cards'), ('wallet', 'Stablecoin wallet'),
       ('transactions', 'Activity & cashflow'), ('rewards', 'Rewards'), ('verification', 'Verification tiers'),
       ('profile', 'Profile')]
WEB = [('dashboard', 'Dashboard'), ('dashboard-dark', 'Dashboard, dark mode'), ('cards', 'Dollar cards'),
       ('wallet', 'Stablecoin wallet'), ('transactions', 'Transactions'), ('transfer', 'Send money'), ('rewards', 'Rewards')]
DEVICES = [('desktop', 'Desktop'), ('tablet', 'Tablet'), ('mobile', 'Mobile')]
# brand identity pages (rendered from the identity PDF); wide = full row
BRAND = [('01-cover', 'Brand guidelines cover: the Cashless logo on Deep Neutral Black', True),
         ('04-mark', 'The mark: a letter C made of two arrows', False),
         ('05-mark-versions', 'Mark versions: primary, dark, reversed and mono', False),
         ('06-logo', 'The logo on light and dark backgrounds', False),
         ('07-clear-space', 'Clear space and minimum size', False),
         ('08-misuse', 'Logo misuse: do not stretch, recolour, rotate or place on low contrast', False),
         ('09-colour', 'Colour: Bright Blue, Deep Neutral Black and the secondary colours', False),
         ('10-typography', 'Typography: Inter, with the type hierarchy', False),
         ('12-in-use', 'In use: the app icon and the app', False)]
# the two arrows of the mark (from the logo file), viewBox 0 0 65.48 86.16
TOP = '65.48 8.25 65.48 40.84 56.47 35.53 23.86 16.3 0 30.37 0 19.9 14.99 11.06 23.86 5.84 32.73 11.06 56.47 25.07 56.47 13.4 42.62 5.23 51.49 0 56.47 2.94 65.48 8.25'
BOTTOM = '0 77.91 0 45.31 9.01 50.63 41.63 69.86 65.48 55.79 65.48 66.25 50.5 75.09 41.63 80.32 32.75 75.09 9.01 61.09 9.01 72.75 22.86 80.92 13.99 86.16 9.01 83.22 0 77.91'


def mark(color, still=False):
    return (f'<svg class="cl-mark{" still" if still else ""}" viewBox="0 0 65.48 86.16" aria-hidden="true"><g class="s">'
            f'<polygon class="t" points="{TOP}" fill="{color}"/><polygon class="b" points="{BOTTOM}" fill="{color}"/></g></svg>')


def brand():
    figs = ''.join(f'<figure class="{"wide " if wide else ""}rv">{img(f"{REL}/brand/{f}.webp", f"Cashless brand identity: {alt}")}</figure>'
                   for f, alt, wide in BRAND)
    return f'<div class="cs-brand">{figs}</div>'



def img(path, alt, cls='', eager=False, extra=''):
    with Image.open(os.path.join(ROOT, path.replace('../../', ''))) as im:
        w, h = im.size
    lazy = '' if eager else ' loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="{path}" alt="{esc(alt)}"{lazy} decoding="async" width="{w}" height="{h}"{extra}>'


def rail():
    cards = []
    for i, (slug, label) in enumerate(APP, 1):
        src = f'{REL}/app/app-{i:02d}-{slug}.webp'
        cards.append(f'<figure class="cs-phone"><div class="scr">{img(src, f"Cashless app: {label} screen")}</div>'
                     f'<figcaption><i>{i:02d}</i>{esc(label)}</figcaption></figure>')
    return ('<div class="cs-rail" tabindex="0" role="region" aria-label="Cashless app screens, scroll sideways">'
            + ''.join(cards) + '</div>')


def viewer():
    btns, imgs = [], []
    for i, (slug, label) in enumerate(WEB):
        on = i == 0
        btns.append(f'<button type="button" aria-pressed="{str(on).lower()}" data-url="Cashless web app"><i>{i+1:02d}</i>{esc(label)}</button>')
        imgs.append(img(f'{REL}/console/web-{i+1:02d}-{slug}.webp', f'Cashless web app: {label}', cls='on' if on else '', eager=on))
    return ('<div class="cs-console" data-viewer>'
            f'<div class="cs-list" role="group" aria-label="Web app screens">{"".join(btns)}</div>'
            '<div class="cs-browser"><div class="cs-bar" aria-hidden="true"><b></b><b></b><b></b><span>Cashless web app</span></div>'
            f'<div class="cs-stage">{"".join(imgs)}</div></div></div>')


def pages():
    out = []
    for dev, label in DEVICES:
        tiles = sorted(glob.glob(f'{P}/web/{dev}-*.webp'))
        ims = ''.join(img(f'{REL}/web/{os.path.basename(t)}',
                          f'Cashless landing page, {label.lower()} layout' + ('' if k == 0 else f', continued ({k+1})'),
                          eager=(dev == 'desktop' and k == 0)) for k, t in enumerate(tiles))
        hidden = '' if dev == 'desktop' else ' hidden'
        out.append(f'<div class="cs-pages" data-page="{dev}"{hidden}>{ims}</div>')
    return ''.join(out)


nxt, nxt_name = next_of(SLUG)

SECTIONS = f'''<section class="cs-hero"><div class="wrap"><div class="proj"><div class="frame rv" style="aspect-ratio:auto">{img(f"{REL}/hero.webp", "The Cashless landing page on a tablet: Money that moves with you", eager=True, extra=' fetchpriority="high"')}</div></div></div></section>

<section class="sect"><div class="wrap"><div class="split">
<div class="rv" style="display:grid;gap:clamp(28px,3.6vw,52px)">
<div><h2 class="ds" style="margin-bottom:14px">The brief</h2><p class="lede" style="max-width:62ch">Most Nigerians keep their money in four places: a bank app for transfers, another for dollars, an exchange for crypto and a USSD code for every recharge. Cashless puts it all in one account, and came to Graphcent for the brand, the product design, the web app frontend and the landing page.</p></div>
<div><h2 class="ds" style="margin-bottom:14px">The approach</h2><p class="lede" style="max-width:62ch">One account, two currencies. A single switch moves the whole app between the Naira and Dollar accounts, so sending, paying bills and funding a dollar card all work the same way. The landing page uses the app&rsquo;s real components rather than pictures of them, so the site and the product can never drift apart.</p></div>
</div>
<div class="rv"><h3 class="small" style="margin-bottom:16px">Scope</h3><ol class="cs-scope">
<li><i>01</i><b>Brand identity</b><span>January 2025: the mark, logo and colours. Later, a loader that animates the mark.</span></li>
<li><i>02</i><b>App design</b><span>Every screen and the design system in Figma, from sign-up and BVN checks to cards, bills and rewards.</span></li>
<li><i>03</i><b>Web app frontend</b><span>React and TypeScript, phone to desktop, light and dark, ready for the client&rsquo;s backend team.</span></li>
<li><i>04</i><b>Dollar cards &amp; stablecoins</b><span>Virtual USD cards and a USDT and USDC wallet in cold storage, next to the naira.</span></li>
<li><i>05</i><b>Landing page</b><span>Designed and built: live widgets, scroll motion and a layout for every screen size.</span></li>
</ol></div>
</div>
<div class="cs-nums rv" style="margin-top:clamp(40px,6vw,88px)">
<div><div class="n"><span data-count="2" data-suffix="" data-plain="false">2</span></div><div class="k">Currencies, one account</div></div>
<div><div class="n"><span data-count="3" data-suffix="" data-plain="false">3</span></div><div class="k">Verification tiers</div></div>
<div><div class="n"><span data-count="2" data-suffix="" data-plain="false">2</span></div><div class="k">Themes, light and dark</div></div>
<div><div class="n"><span data-count="3" data-suffix="" data-plain="false">3</span></div><div class="k">Screen sizes, one codebase</div></div>
</div>
</div></section>

<section class="sect dark"><div class="wrap">
<div class="cs-head"><div><p class="eyebrow">01 &nbsp;Brand identity</p><h2 class="dm rv">TWO ARROWS,<br>ONE LETTER C.</h2></div></div>
<div data-anim>
<div class="cs-loaders">
<figure class="cl-tile big rv" style="--tile-bg:#131418">{mark("#0082FC")}<figcaption>The loader, live</figcaption></figure>
<figure class="cl-tile rv" style="--tile-bg:#0082FC">{mark("#ffffff", True)}<figcaption>On Bright Blue</figcaption></figure>
<figure class="cl-tile rv" style="--tile-bg:#ffffff;--tile-fg:#131418">{mark("#0082FC", True)}<figcaption>On white</figcaption></figure>
</div>
<div class="cs-loaders-foot"><p>The mark is a letter C built from two arrows, for money moving both ways. The guidelines below set out the logo, colour and type; the loader puts the mark to work: the arrows nudge apart, then the mark turns half a circle so they swap places. The mark reads the same upside down, so the loop never jumps.</p><button type="button" class="btn btn-ghost btn-sm" data-anim-toggle aria-pressed="false">Pause animation</button></div>
</div>
{brand()}
</div></section>

<section class="sect"><div class="wrap"><div class="cs-railwrap">
<div class="cs-head"><div><p class="eyebrow">02 &nbsp;App</p><h2 class="dm rv">EVERY NAIRA AND DOLLAR,<br>IN ONE PLACE.</h2></div>
<div class="cs-tools"><button type="button" class="cs-btn" data-prev aria-label="Previous screens">&larr;</button><button type="button" class="cs-btn" data-next aria-label="Next screens">&rarr;</button></div></div>
{rail()}
<div class="cs-railbar" aria-hidden="true"><i></i></div>
</div></div></section>

<section class="sect dark"><div class="wrap">
<div class="cs-head"><div><p class="eyebrow">03 &nbsp;Web app</p><h2 class="dm rv">THE SAME APP,<br>ON A BIG SCREEN.</h2></div></div>
<div class="proj" style="margin-bottom:clamp(28px,4vw,56px)"><div class="frame rv" style="aspect-ratio:auto">{img(f"{REL}/mockup-laptop.webp", "The Cashless web app dashboard on a laptop, with the Dollar Cards screen on a phone in front")}</div></div>
{viewer()}
</div></section>

<section class="sect"><div class="wrap"><div class="cs-devices" data-devices data-device="desktop">
<div class="cs-head"><div><p class="eyebrow">04 &nbsp;Landing page</p><h2 class="dm rv">BUILT FROM<br>THE REAL APP.</h2></div>
<div class="cs-tools"><div class="filters" role="group" aria-label="Choose a screen size"><button type="button" data-device-btn="desktop" aria-pressed="true">Desktop</button><button type="button" data-device-btn="tablet" aria-pressed="false">Tablet</button><button type="button" data-device-btn="mobile" aria-pressed="false">Mobile</button></div></div></div>
<div class="cs-frame"><div class="cs-browser"><div class="cs-bar" aria-hidden="true"><b></b><b></b><b></b><span>Cashless landing page</span></div>
<div class="cs-screen" tabindex="0" role="region" aria-label="Cashless landing page preview, scroll to explore">{pages()}</div></div></div>
<p class="cs-hint"><span>Scroll inside the screen</span><button type="button" class="btn btn-ghost btn-sm" data-autoplay aria-pressed="false">Auto-scroll</button></p>
</div></div></section>
'''

NEXT = (f'<section class="sect dark"><div class="wrap"><div class="nextproj"><span class="small">Credits &nbsp;&nbsp; Brand identity, product design, frontend and landing page by Graphcent. Backend by the Cashless team.</span>'
        f'<a class="tlink" href="../../work/{nxt}/index.html">Next project: {nxt_name}<span class="ar" aria-hidden="true">&rarr;</span></a></div></div></section>')

f = os.path.join(ROOT, f'work/{SLUG}/index.html')
if not os.path.exists(f):
    os.makedirs(os.path.dirname(f), exist_ok=True)
    shutil.copy(os.path.join(ROOT, 'work/wataniya/index.html'), f)
s = open(f, encoding='utf-8').read()

# hero copy and details
s = re.sub(r'<h1 class="dl rv">[^<]*</h1><p class="lede rv">.*?</p>',
           '<h1 class="dl rv">CASHLESS</h1><p class="lede rv">A fintech app for Nigeria: naira, dollars and stablecoins in one account. '
           'We designed the brand and the product, built the web app frontend and designed and built the landing page.</p>', s, count=1, flags=re.S)
facts = [('Client', 'Cashless'), ('Category', 'Fintech brand & product'),
         ('Scope', 'Brand, app, web app, landing page'),
         ('Services', 'Brand Identity, UI/UX Design, App Design, Design System, Frontend Development, Landing Page')]
fh = ''.join(f'<div class="fact"><div class="k">{k}</div><div class="v">{esc(v)}</div></div>' for k, v in facts)
s = re.sub(r'<div class="facts phero-facts rv" data-n="\d">.*?</div></div></div></section>',
           f'<div class="facts phero-facts rv" data-n="4">{fh}</div></div></section>', s, count=1, flags=re.S)

# body and next-project strip
a = s.index('</section>', s.index('class="sect dark phero"')) + len('</section>')
b = s.index('<section class="sect dark"><div class="wrap"><div class="nextproj">')
c = s.index('</section>', b) + len('</section>')
s = s[:a] + '\n' + SECTIONS + NEXT + s[c:]

# head: title and description (seo.py fills canonical, images and structured data)
title = 'Cashless: Brand Identity, Fintech App and Landing Page: Graphcent'
desc = ('Cashless: naira, dollars and stablecoins in one account. Brand identity, product design, '
        'web app frontend and landing page by Graphcent, Kano.')
s = re.sub(r'<title>.*?</title>', f'<title>{esc(title)}</title>', s, count=1)
for prop in ('og:title', 'twitter:title'):
    s = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*', rf'\g<1>{esc(title)}', s)
for prop in ('description', 'og:description', 'twitter:description'):
    s = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*', rf'\g<1>{esc(desc)}', s)
s = s.replace('https://graphcent.com/work/wataniya/', f'https://graphcent.com/work/{SLUG}/')
open(f, 'w', encoding='utf-8').write(s)
print('built', f)

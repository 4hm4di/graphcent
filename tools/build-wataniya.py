"""Build the Wataniya case study page from the images in assets/projects/wataniya.

Run from the site root:  python3 tools/build-wataniya.py . [--placeholders]
--placeholders  draws labelled stand-in images for any screen not exported yet.
The page body between the hero and the "next project" strip is regenerated
each run, so re-running after new exports simply drops them in.
"""
import sys, os, re, glob, html
from PIL import Image, ImageDraw, ImageFont

ROOT = sys.argv[1]
PLACEHOLDERS = '--placeholders' in sys.argv
P = os.path.join(ROOT, 'assets/projects/wataniya')
REL = '../../assets/projects/wataniya'
esc = lambda t: html.escape(t, quote=True)

CUSTOMER = [('onboarding', 'Welcome'), ('delivery', 'Fast delivery'), ('home', 'Home'),
            ('browse', 'Browse products'), ('product', 'Product details'), ('cart', 'Cart'),
            ('checkout', 'Checkout'), ('payment', 'Payment'), ('paid', 'Order confirmed'),
            ('tracking', 'Order tracking'), ('wallet', 'Wallet & credit'), ('orders', 'Order history')]
RIDER = [('onboarding', 'Welcome'), ('home', 'Today\'s deliveries'), ('search', 'Shipment search'),
         ('detail', 'Delivery detail'), ('tracking', 'Live navigation'), ('completed', 'Delivery completed'),
         ('profile', 'Rider profile')]
DISTRIBUTOR = [('dashboard', 'Dashboard'), ('inventory', 'Inventory monitoring'),
               ('incoming', 'Incoming orders'), ('dispatch', 'Dispatch'), ('products', 'Products')]
ADMIN = [('control-tower', 'Control tower'), ('orders', 'Orders'), ('credit', 'Credit management')]
DEVICES = [('desktop', 'Desktop', 1440), ('tablet', 'Tablet', 768), ('mobile', 'Mobile', 390)]


def font(sz):
    for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',):
        if os.path.exists(f):
            return ImageFont.truetype(f, sz)
    return ImageFont.load_default()


def placeholder(path, w, h, label):
    """Labelled stand-in so the layout can be built and tested before exports arrive."""
    if os.path.exists(path) or not PLACEHOLDERS:
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im = Image.new('RGB', (w, h), (232, 236, 245))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w - 1, h - 1], outline=(37, 99, 235), width=max(2, w // 300))
    f = font(max(18, w // 18))
    tw = d.textlength(label, font=f)
    d.text(((w - tw) / 2, h / 2 - f.size), label, fill=(30, 41, 59), font=f)
    f2 = font(max(12, w // 40))
    s = 'placeholder, export pending'
    d.text(((w - d.textlength(s, font=f2)) / 2, h / 2 + f.size * .6), s, fill=(100, 116, 139), font=f2)
    im.save(path, 'WEBP', quality=70)


def size(path):
    with Image.open(path) as im:
        return im.size


# ---------- images (placeholders when missing) ----------
placeholder(f'{P}/hero.webp', 2400, 2248, 'Landing page hero')
for group, items in (('customer', CUSTOMER), ('rider', RIDER)):
    for i, (slug, label) in enumerate(items, 1):
        placeholder(f'{P}/app/{group}-{i:02d}-{slug}.webp', 600, 1334, label)
for group, items in (('distributor', DISTRIBUTOR), ('admin', ADMIN)):
    for i, (slug, label) in enumerate(items, 1):
        placeholder(f'{P}/console/{group}-{i:02d}-{slug}.webp', 1800, 1280, label)
if PLACEHOLDERS:
    for dev, label, w in DEVICES:
        if not glob.glob(f'{P}/web/{dev}-*.webp'):
            for k in range(1, 4):
                placeholder(f'{P}/web/{dev}-{k:02d}.webp', w, int(w * 1.6), f'{label} page, part {k}')


# ---------- markup ----------
def img(path, alt, cls='', eager=False, extra=''):
    w, h = size(os.path.join(ROOT, path.replace('../../', '')))
    lazy = '' if eager else ' loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="{path}" alt="{esc(alt)}"{lazy} decoding="async" width="{w}" height="{h}"{extra}>'


def rail(group, items, title):
    cards = []
    for i, (slug, label) in enumerate(items, 1):
        src = f'{REL}/app/{group}-{i:02d}-{slug}.webp'
        cards.append(f'<figure class="cs-phone"><div class="scr">{img(src, f"Wataniya {title}: {label} screen")}</div>'
                     f'<figcaption><i>{i:02d}</i>{esc(label)}</figcaption></figure>')
    return (f'<div class="cs-rail" tabindex="0" role="region" aria-label="Wataniya {title} screens, scroll sideways">'
            + ''.join(cards) + '</div>')


def viewer(group, items, title, url):
    btns, imgs = [], []
    for i, (slug, label) in enumerate(items):
        on = i == 0
        btns.append(f'<button type="button" aria-pressed="{str(on).lower()}" data-url="{esc(url)}"><i>{i+1:02d}</i>{esc(label)}</button>')
        src = f'{REL}/console/{group}-{i+1:02d}-{slug}.webp'
        imgs.append(img(src, f'Wataniya {title}: {label}', cls='on' if on else '', eager=on))
    return (f'<div class="cs-console" data-viewer>'
            f'<div class="cs-list" role="group" aria-label="{esc(title)} screens">{"".join(btns)}</div>'
            f'<div class="cs-browser"><div class="cs-bar" aria-hidden="true"><b></b><b></b><b></b><span>{esc(url)}</span></div>'
            f'<div class="cs-stage">{"".join(imgs)}</div></div></div>')


def pages():
    out = []
    for dev, label, _ in DEVICES:
        tiles = sorted(glob.glob(f'{P}/web/{dev}-*.webp'))
        ims = ''.join(img(f'{REL}/web/{os.path.basename(t)}',
                          f'Wataniya landing page, {label.lower()} layout' + ('' if k == 0 else f', continued ({k+1})'),
                          eager=(dev == 'desktop' and k == 0)) for k, t in enumerate(tiles))
        hidden = '' if dev == 'desktop' else ' hidden'
        out.append(f'<div class="cs-pages" data-page="{dev}"{hidden}>{ims}</div>')
    return ''.join(out)


SECTIONS = f'''<section class="cs-hero"><div class="wrap"><div class="proj"><div class="frame rv" style="aspect-ratio:auto">{img(f"{REL}/hero.webp", "Wataniya landing page hero: Run your distribution network on Wataniya, with the dashboard connecting retailers, distributors and delivery operations", eager=True, extra=' fetchpriority="high"')}</div></div></div></section>

<section class="sect"><div class="wrap"><div class="split">
<div class="rv" style="display:grid;gap:clamp(28px,3.6vw,52px)">
<div><h2 class="ds" style="margin-bottom:14px">The brief</h2><p class="lede" style="max-width:62ch">Wataniya came to Graphcent for a revamp of their system&rsquo;s UI design, end to end: from the app retailers order on, through the inventory dashboards and console where distributors and administrators run the network, to the landing page that introduces it all.</p></div>
<div><h2 class="ds" style="margin-bottom:14px">The approach</h2><p class="lede" style="max-width:62ch">One product, not five separate designs. A single design system sits under every surface, so an order reads the same whether it is placed in the app, picked up on the dashboard or followed on the road.</p></div>
</div>
<div class="rv"><h3 class="small" style="margin-bottom:16px">Scope</h3><ol class="cs-scope">
<li><i>01</i><b>Customer app</b><span>Browsing, ordering, payment, credit and order tracking for retailers.</span></li>
<li><i>02</i><b>Rider app</b><span>Deliveries, search and live tracking for drivers on the road.</span></li>
<li><i>03</i><b>Distributor dashboard</b><span>Incoming orders, inventory monitoring, dispatch and products.</span></li>
<li><i>04</i><b>Admin console</b><span>The control tower: orders, retailers, distributors, drivers and credit.</span></li>
<li><i>05</i><b>Landing page</b><span>The platform&rsquo;s front door, with retailer and sales pages, at desktop, tablet and mobile.</span></li>
</ol></div>
</div>
<div class="cs-nums rv" style="margin-top:clamp(40px,6vw,88px)">
<div><div class="n"><span data-count="28" data-suffix="" data-plain="false">28</span></div><div class="k">Customer app screens</div></div>
<div><div class="n"><span data-count="9" data-suffix="" data-plain="false">9</span></div><div class="k">Rider app screens</div></div>
<div><div class="n"><span data-count="36" data-suffix="" data-plain="false">36</span></div><div class="k">Dashboard &amp; console screens</div></div>
<div><div class="n"><span data-count="9" data-suffix="" data-plain="false">9</span></div><div class="k">Web layouts, 3 pages &times; 3 sizes</div></div>
</div>
</div></section>

<section class="sect dark" data-sets><div class="wrap"><div class="cs-railwrap">
<div class="cs-head"><div><p class="eyebrow">01 &nbsp;Apps</p><h2 class="dm rv">EVERY ORDER STARTS<br>IN SOMEONE&rsquo;S HAND.</h2></div>
<div class="cs-tools"><div class="filters" role="group" aria-label="Choose an app"><button type="button" data-set="customer" aria-pressed="true">Customer app</button><button type="button" data-set="rider" aria-pressed="false">Rider app</button></div>
<button type="button" class="cs-btn" data-prev aria-label="Previous screens">&larr;</button><button type="button" class="cs-btn" data-next aria-label="Next screens">&rarr;</button></div></div>
<div class="cs-set" data-set-panel="customer">{rail("customer", CUSTOMER, "customer app")}</div>
<div class="cs-set" data-set-panel="rider" hidden>{rail("rider", RIDER, "rider app")}</div>
<div class="cs-railbar" aria-hidden="true"><i></i></div>
</div></div></section>

<section class="sect" data-sets><div class="wrap">
<div class="cs-head"><div><p class="eyebrow">02 &nbsp;Dashboards &amp; console</p><h2 class="dm rv">WHERE THE NETWORK<br>IS RUN.</h2></div>
<div class="cs-tools"><div class="filters" role="group" aria-label="Choose a console"><button type="button" data-set="distributor" aria-pressed="true">Distributor dashboard</button><button type="button" data-set="admin" aria-pressed="false">Admin console</button></div></div></div>
<div class="cs-set" data-set-panel="distributor">{viewer("distributor", DISTRIBUTOR, "Distributor dashboard", "app.wataniya.com/distributor")}</div>
<div class="cs-set" data-set-panel="admin" hidden>{viewer("admin", ADMIN, "Admin console", "Wataniya admin console")}</div>
</div></section>

<section class="sect dark"><div class="wrap"><div class="cs-devices" data-devices data-device="desktop">
<div class="cs-head"><div><p class="eyebrow">03 &nbsp;Landing page</p><h2 class="dm rv">ONE PAGE,<br>EVERY SCREEN.</h2></div>
<div class="cs-tools"><div class="filters" role="group" aria-label="Choose a screen size"><button type="button" data-device-btn="desktop" aria-pressed="true">Desktop</button><button type="button" data-device-btn="tablet" aria-pressed="false">Tablet</button><button type="button" data-device-btn="mobile" aria-pressed="false">Mobile</button></div></div></div>
<div class="cs-frame"><div class="cs-browser"><div class="cs-bar" aria-hidden="true"><b></b><b></b><b></b><span>wataniya.com</span></div>
<div class="cs-screen" tabindex="0" role="region" aria-label="Wataniya landing page preview, scroll to explore">{pages()}</div></div></div>
<p class="cs-hint"><span>Scroll inside the screen</span><button type="button" class="btn btn-ghost btn-sm" data-autoplay aria-pressed="false">Auto-scroll</button></p>
</div></div></section>
'''

f = os.path.join(ROOT, 'work/wataniya/index.html')
s = open(f, encoding='utf-8').read()

# hero copy and details
s = re.sub(r'(<h1 class="dl rv">WATANIYA</h1><p class="lede rv">).*?(</p>)',
           r"\1A revamp of Wataniya&rsquo;s system UI, end to end: the customer and rider apps, the inventory dashboards and admin console, and the landing page.\2", s, count=1)
facts = [('Client', 'Wataniya'), ('Category', 'System UI revamp'),
         ('Scope', 'Apps, dashboards & console, landing page'),
         ('Services', 'UI/UX Design, App Design, Dashboard Design, Landing Page, Design System')]
fh = ''.join(f'<div class="fact"><div class="k">{k}</div><div class="v">{esc(v)}</div></div>' for k, v in facts)
s = re.sub(r'<div class="facts phero-facts rv" data-n="\d">.*?</div></div></div></section>',
           f'<div class="facts phero-facts rv" data-n="4">{fh}</div></div></section>', s, count=1, flags=re.S)

# body: everything between the hero and the "next project" strip
a = s.index('</section>', s.index('class="sect dark phero"')) + len('</section>')
b = s.index('<section class="sect dark"><div class="wrap"><div class="nextproj">')
s = s[:a] + '\n' + SECTIONS + s[b:]

# head: title and description
title = 'Wataniya: System UI Revamp, Apps, Dashboards and Landing Page: Graphcent'
desc = ('Wataniya: a revamp of the whole system UI by Graphcent, from the customer and rider '
        'apps and the inventory dashboards and admin console to the landing page.')
s = re.sub(r'<title>.*?</title>', f'<title>{esc(title)}</title>', s, count=1)
for prop in ('og:title', 'twitter:title'):
    s = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*', rf'\g<1>{esc(title)}', s)
for prop in ('description', 'og:description', 'twitter:description'):
    s = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*', rf'\g<1>{esc(desc)}', s)

# the page's own script
if 'assets/js/case.js' not in s:
    s = s.replace('<script src="../../assets/js/site.js"></script>',
                  '<script src="../../assets/js/site.js"></script><script src="../../assets/js/case.js" defer></script>')
open(f, 'w', encoding='utf-8').write(s)
print('built', f)

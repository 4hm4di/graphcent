"""StateLode case study: the web handoff, live. Each function returns the inside of one section.
Styles: assets/projects/statelode/kit.css  Script: assets/projects/statelode/kit.js"""
import json, re, os
H = '../../assets/projects/statelode/handoff'
O = 'M-13.8 -104L138.2 -104L127.25 -67.5L105.85 -67.5C20.25 -67.5 3.75 -12.5 -81.85 -12.5L-103.25 -12.5L-94.4 -42C-84.13 -76.24 -48.04 -104 -13.8 -104Z'
V = 'M117.95 -36.5L96.55 -36.5C10.95 -36.5 1.05 -3.5 -84.55 -3.5L-105.95 -3.5L-117.95 36.5L-96.55 36.5C-10.95 36.5 -1.05 3.5 84.55 3.5L105.95 3.5Z'
LN = 'M-128 16.5L-90.55 16.5C-4.95 16.5 4.95 -16.5 90.55 -16.5L128 -16.5'
SO = 'M-13.8 -104L138.2 -104L127.4 -68L106 -68C20.4 -68 5.85 -19.5 -79.75 -19.5L-101.15 -19.5L-94.4 -42C-84.13 -76.24 -48.04 -104 -13.8 -104Z'
SV = 'M116.6 -32L95.2 -32C9.6 -32 0.15 -0.5 -85.45 -0.5L-106.85 -0.5L-116.6 32L-95.2 32C-9.6 32 -0.15 0.5 85.45 0.5L106.85 0.5Z'
flow = lambda i, c='sl-flow': (f'<svg class="{c}" viewBox="-138.2 -104 276.4 208" aria-hidden="true"><clipPath id="{i}"><path d="{V}"/></clipPath><path class="sl-flow-rock" d="{O}"/>'
    f'<g transform="rotate(180)"><path class="sl-flow-rock" d="{O}"/></g><path class="sl-flow-bed" d="{V}"/><g clip-path="url(#{i})"><path class="sl-flow-vein" d="{LN}" pathLength="1"/></g></svg>')
HAND = f'<svg class="sl-hand" viewBox="-138.2 -104 276.4 208" aria-hidden="true"><path class="sl-hand-1" d="{SO}"/><path class="sl-hand-2" d="{SV}"/><g transform="rotate(180)"><path class="sl-hand-3" d="{SO}"/></g></svg>'
icon = lambda n: f'<svg class="sl-icon" viewBox="0 0 24 24" aria-hidden="true"><use href="{H}/icons/sprite.svg#{n}"/></svg>'

def handoff(num):
    kit = [('24', 'logo files, for dark, light and small sizes'), ('6', 'loaders, as CSS, SVG and React'), ('64', 'line icons in one sprite'),
           ('3', 'token formats: CSS, JSON and Tailwind'), ('2', 'open-source typefaces, ready to self-host'), ('6', 'share images and avatars, plus the favicon set')]
    return (f'<div class="cs-live cs-devices" data-live data-device="desktop"><div class="cs-head"><div><p class="eyebrow">{num} &nbsp;Web handoff</p><h2 class="dm rv">WHAT WE HANDED<br>THEIR DEVELOPERS.</h2></div>'
        '<div class="cs-tools"><div class="filters" role="group" aria-label="Choose a screen size"><button type="button" data-device-btn="desktop" aria-pressed="true">Desktop</button><button type="button" data-device-btn="tablet" aria-pressed="false">Tablet</button><button type="button" data-device-btn="mobile" aria-pressed="false">Mobile</button></div></div></div>'
        '<p class="lede rv" style="max-width:62ch;margin-bottom:clamp(22px,3vw,36px)">Beyond the guide, StateLode got the brand as working code: a website and a web app concept to build from. Both run below. Open a task, answer the agent, switch the theme.</p>'
        f'<div class="cs-frame"><div class="cs-browser"><div class="cs-bar"><b aria-hidden="true"></b><b aria-hidden="true"></b><b aria-hidden="true"></b><span data-fixed>Graphcent concept</span><a href="{H}/webapp/app.html" target="_blank" rel="noopener">Open <span aria-hidden="true">&#8599;</span></a></div>'
        f'<div class="cs-viewport"><img class="cs-poster" src="../../assets/projects/statelode/poster-handoff.webp" alt="" loading="lazy" decoding="async" width="1440" height="900"><iframe src="{H}/webapp/app.html" title="StateLode web app concept by Graphcent" loading="lazy"></iframe></div></div></div>'
        f'<div class="cs-pages-pick" role="group" aria-label="Choose a concept"><button type="button" data-live-page="{H}/webapp/app.html" aria-pressed="true">Web app concept</button><button type="button" data-live-page="{H}/webapp/site.html" aria-pressed="false">Website concept</button></div>'
        '<p class="small" style="margin-top:clamp(18px,2.4vw,28px);opacity:.75">Concepts by Graphcent, with sample data. StateLode&rsquo;s team chose their own direction for the live site.</p>'
        '<ul class="slk-list rv">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in kit) + '</ul></div>')

def loaders(num):
    T = [(flow('slf'), 'Flow', 'The main loader. The vein fills, then runs out.'), (f'<span class="slk-hand">{HAND}<span>Codex is picking up ATL-126</span></span>', 'Handoff', 'Small and inline. The three pieces light in turn.'),
         ('<span class="slk-prog"><svg class="sl-progress" viewBox="0 0 400 40" preserveAspectRatio="none" aria-hidden="true"><path class="sl-progress-bed" d="M4 28C200 28 200 12 396 12"/><path class="sl-progress-vein" d="M4 28C200 28 200 12 396 12"/></svg><output>0%</output></span>', 'Progress', 'For when the amount is known.'),
         ('<span class="slk-live"><span class="sl-live"></span>Working now</span>', 'Live dot', 'An agent is on this task right now.'),
         ('<span class="slk-skel"><span class="sl-skeleton" style="width:38%;height:12px"></span><span class="sl-skeleton" style="width:92%;height:18px"></span><span class="sl-skeleton" style="width:64%;height:12px"></span></span>', 'Skeleton', 'Content is on its way.'),
         (flow('slr', 'sl-flow sl-reveal'), 'Reveal', 'Plays once, when the app opens.')]
    cards = ''.join(f'<li><div class="slk-stage" data-l="{n.lower().replace(" ", "-")}">{a}{"<button type=button class=slk-replay>Replay</button>" if n == "Reveal" else ""}</div><h3>{n}</h3><p>{d}</p></li>' for a, n, d in T)
    return (f'<div class="slk" data-slk data-theme="dark"><div class="cs-head"><div><p class="eyebrow">{num} &nbsp;Loaders</p><h2 class="dm rv">THE VEIN<br>KEEPS MOVING.</h2></div>'
        '<div class="cs-tools"><div class="filters" role="group" aria-label="Loader background"><button type="button" data-slk-theme="dark" aria-pressed="true">Rock</button><button type="button" data-slk-theme="light" aria-pressed="false">Quartz</button></div></div></div>'
        '<p class="lede rv" style="max-width:62ch;margin-bottom:clamp(22px,3vw,36px)">Six loaders, running live here. The main ones are the logo itself, with the gold filling the vein. Each has a still version for people who turn motion off.</p>'
        f'<ul class="slk-grid">{cards}</ul></div>')

def components(num, root):
    names = re.findall(r'<symbol id="([^"]+)"', open(os.path.join(root, 'assets/projects/statelode/handoff/icons/sprite.svg')).read())
    st = ''.join(f'<span class="sl-status sl-status-{k}">{v}</span>' for k, v in [('backlog', 'Backlog'), ('progress', 'In progress'), ('review', 'In review'), ('done', 'Done'), ('blocked', 'Blocked')])
    return (f'<div class="slk" data-slk data-theme="light"><div class="cs-head"><div><p class="eyebrow">{num} &nbsp;Buttons &amp; messages</p><h2 class="dm rv">ONE GOLD BUTTON<br>PER PAGE.</h2></div>'
        '<div class="cs-tools"><div class="filters" role="group" aria-label="Component theme"><button type="button" data-slk-theme="light" aria-pressed="true">Light</button><button type="button" data-slk-theme="dark" aria-pressed="false">Dark</button></div></div></div>'
        '<p class="lede rv" style="max-width:62ch;margin-bottom:clamp(22px,3vw,36px)">The parts the product is made of. Corners are round, the way StateLode runs them on its live site today. Press a button to see it work.</p>'
        '<div class="slk-board">'
        f'<div class="slk-cell slk-wide"><h3>Buttons</h3><div class="slk-row"><button type="button" class="sl-btn sl-btn-gold" data-busy="Starting">Start for free</button><button type="button" class="sl-btn sl-btn-primary" data-busy="Approving">Approve</button><button type="button" class="sl-btn sl-btn-secondary" data-busy="Sending">Request changes</button><button type="button" class="sl-btn sl-btn-quiet" data-busy="Copying">Copy prompt</button><button type="button" class="sl-btn sl-btn-danger" data-busy="Deleting">Delete task</button><button type="button" class="sl-btn sl-btn-primary" disabled>Disabled</button></div><template>{HAND}</template></div>'
        f'<div class="slk-cell"><h3>Task card</h3><div class="sl-card sl-card-live"><div class="sl-card-meta"><span class="slk-mono">ATL-126</span><span class="sl-now"><span class="sl-live"></span>Working</span></div><div class="sl-card-title">Fix duplicate webhooks</div><div class="sl-card-meta"><span>Claude Code</span><span>3 of 6 checks</span></div></div></div>'
        '<div class="slk-cell"><h3>Message</h3><div class="sl-toast"><p>Codex finished ATL-115.</p><button type="button">Review</button></div><div class="sl-banner sl-banner-live"><p><strong>Claude Code needs an answer.</strong> Should a retry use the same payment ID?</p></div></div>'
        f'<div class="slk-cell"><h3>Status</h3><div class="slk-row slk-st">{st}</div></div>'
        '<div class="slk-cell"><h3>Field</h3><label class="sl-field">Task name<input type="text" value="Refresh invite emails"><small>Shown to every agent on the board.</small></label></div>'
        f'<div class="slk-cell slk-wide"><h3>Icons</h3><div class="slk-icons" role="img" aria-label="{len(names)} line icons">{"".join(icon(n) for n in names)}</div><p class="slk-note">{len(names)} icons picked from Hugeicons (MIT), on a 24 px grid with a 1.5 px line.</p></div>'
        '</div></div>')

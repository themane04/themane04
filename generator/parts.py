"""Everything below the header: section titles, about, stats, Feria, Clavis, work cards, stack, how I work, footer, buttons."""

from lib import (ANTON, ASSETS, CARD, EASE, GOLD, GOLD_DARK, INTER5, INTER6, INTER7, LINE, MONO, MONO7, MUTED, OUT,
                 TEXT, WHITE, arrow, check, icon_d, jpeg, lion_symbol, num, rounded_rect_path, save, star, svg)

PROJECTS = ASSETS / "projects"
W = 1280

INTRO_CSS = f"""
.up{{animation:up .9s {EASE} both}}
@keyframes up{{from{{opacity:0;transform:translateY(18px)}}}}
.edge{{transform-box:fill-box;transform-origin:left;animation:edge 1.2s {EASE} both}}
@keyframes edge{{from{{transform:scaleX(0)}}}}
.beam{{stroke-dasharray:70 930;animation:beam 9s linear infinite}}
@keyframes beam{{from{{stroke-dashoffset:1000}}to{{stroke-dashoffset:0}}}}
.pulse{{transform-box:fill-box;transform-origin:center;animation:pulse 2s ease-in-out infinite}}
@keyframes pulse{{50%{{transform:scale(1.8);opacity:.35}}}}
.kb{{transform-box:fill-box;transform-origin:center;animation:kb 16s ease-in-out infinite alternate}}
@keyframes kb{{from{{transform:scale(1)}}to{{transform:scale(1.07) translate(-8px,-4px)}}}}
.nudge{{animation:nudge 2.4s ease-in-out infinite}}
@keyframes nudge{{0%,60%,100%{{transform:none}}30%{{transform:translateX(5px)}}}}
"""


def frame(w, h, beam_delay=0.0, glow=True, rx=20):
    """Dark card with a gold light beam running around its border."""
    p = rounded_rect_path(0.75, 0.75, w - 1.5, h - 1.5, rx)
    g = (f'<radialGradient id="cg" cx=".15" cy="0" r=".9"><stop offset="0" stop-color="{GOLD}" stop-opacity=".1"/>'
         f'<stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>') if glow else ""
    return (f'<defs>{g}</defs><rect width="{w}" height="{h}" rx="{rx}" fill="#050505"/>'
            + (f'<rect width="{w}" height="{h}" rx="{rx}" fill="url(#cg)"/>' if glow else "")
            + f'<path d="{p}" stroke="{LINE}" stroke-width="1.5"/>'
            f'<path class="beam" d="{p}" pathLength="1000" stroke="{GOLD}" stroke-width="6" stroke-opacity=".18" stroke-linecap="round" style="animation-delay:-{beam_delay}s"/>'
            f'<path class="beam" d="{p}" pathLength="1000" stroke="{GOLD}" stroke-width="1.6" stroke-linecap="round" style="animation-delay:-{beam_delay}s"/>')


def pill(x, y, text, color=TEXT, stroke="#333", fill="none", size=12, ls=0.5, font=INTER6, h=26):
    tw = font.width(text, size, ls)
    w = tw + 22
    return (f'<rect x="{num(x)}" y="{num(y)}" width="{num(w)}" height="{h}" rx="{h / 2}" fill="{fill}" stroke="{stroke}"/>'
            + font.path(text, x + 11, y + h / 2 + font.cap * size / 2, size, color, ls=ls)), w


# ---------------------------------------------------------------- section titles

def titles():
    items = [("01", "ABOUT"), ("02", "OPEN SOURCE"), ("03", "SELECTED WORK"), ("04", "TECH STACK"), ("05", "HOW I WORK")]
    h = 76
    for idx, label in items:
        for theme, fg, ix in (("dark", WHITE, GOLD), ("light", "#0B0B0B", GOLD_DARK)):
            lw = ANTON.width(label, 38, 1.5)
            x0 = 46 + lw + 26
            body = f"""
<defs><linearGradient id="ln" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD}" stop-opacity=".05"/></linearGradient></defs>
<g class="a up">{INTER7.path(idx, 0, 46, 14, ix, ls=3)}{ANTON.path(label, 46, 54, 38, fg, ls=1.5)}</g>
<rect class="a edge" x="{num(x0)}" y="37.5" width="{num(W - 24 - x0)}" height="1.5" fill="url(#ln)" style="animation-delay:.25s"/>
<circle class="a spark" cx="{num(x0)}" cy="38.25" r="2.5" fill="{GOLD}"/>
<rect class="a dia" x="{W - 16}" y="33" width="10" height="10" transform="rotate(45 {W - 11} 38)" fill="none" stroke="{GOLD}" stroke-width="1.5"/>"""
            css = INTRO_CSS + f"""
.spark{{animation:spark 6s {EASE} 1.2s infinite both}}
@keyframes spark{{0%{{transform:translateX(0);opacity:0}}5%{{opacity:1}}55%{{transform:translateX({num(W - 30 - x0)}px);opacity:1}}60%,100%{{transform:translateX({num(W - 30 - x0)}px);opacity:0}}}}
.dia{{animation:dia 6s ease-in-out 1.2s infinite}}
@keyframes dia{{0%,50%,70%,100%{{fill:none}}58%{{fill:{GOLD}}}}}"""
            save(f"title-{label.lower().replace(' ', '-')}-{theme}.svg", svg(W, h, body, css, f"{idx} {label.title()}"))


# ---------------------------------------------------------------- about

def about():
    h = 440
    cols = [
        ("NOW", "Swiss Post & PostFinance",
         "Production apps in agile teams with ASP.NET Core, Angular, Spring Boot, PostgreSQL, Azure and CI/CD."),
        ("STUDIO", "Vekon Studio",
         "My own studio: 25+ client projects, from portfolio sites to platforms, plus rescues "
         "of codebases other developers left half-finished."),
        ("AVAILABLE", "Open for projects",
         "Projects of any size, from websites to full web apps and rescues. Write to info@vekon.studio and we'll find "
         "what fits."),
    ]
    intro = ("Full-stack developer from Switzerland. I build web apps end to end with .NET, Angular and React, "
             "and I get stuck projects back on track.")
    lines = INTER5.wrap(intro, 19, 760)
    body = [frame(W, h, 2)]
    body.append(f'<g class="a up" style="animation-delay:.1s">{ANTON.path("HI, I’M MARJAN", 44, 98, 56, WHITE, ls=1.5)}'
                f'<rect x="{num(44 + ANTON.width("HI, I’M MARJAN", 56, 1.5) + 6)}" y="88" width="10" height="10" fill="{GOLD}"/></g>')
    for i, ln in enumerate(lines):
        body.append(f'<g class="a up" style="animation-delay:{.25 + i * .08:.2f}s">{INTER5.path(ln, 44, 140 + i * 29, 19, TEXT)}</g>')
    # location pill, top right
    loc = "LYSS · SWITZERLAND"
    lw = INTER7.width(loc, 12, 3)
    px = W - 44 - lw - 46
    body.append(f'<g class="a up" style="animation-delay:.3s"><rect x="{num(px)}" y="50" width="{num(lw + 46)}" height="34" rx="17" fill="#0B0B0B" stroke="#3a3220"/>'
                f'<circle class="pulse" cx="{num(px + 20)}" cy="67" r="4" fill="{GOLD}"/><circle cx="{num(px + 20)}" cy="67" r="4" fill="{GOLD}"/>'
                f'{INTER7.path(loc, px + 34, 71.4, 12, GOLD, ls=3)}</g>')
    cw = (W - 88 - 2 * 20) / 3
    for i, (label, title, text) in enumerate(cols):
        x = 44 + i * (cw + 20)
        y = 210
        ch = 196
        tl = INTER5.wrap(text, 15, cw - 48)
        t = "".join(INTER5.path(ln, x + 24, y + 112 + j * 23, 15, TEXT) for j, ln in enumerate(tl))
        body.append(f"""<g class="a up" style="animation-delay:{.45 + i * .15:.2f}s">
<rect x="{num(x)}" y="{y}" width="{num(cw)}" height="{ch}" rx="14" fill="{CARD}" stroke="{LINE}"/>
<rect class="a edge" x="{num(x + 14)}" y="{y}" width="{num(cw - 28)}" height="2.5" fill="{GOLD}" style="animation-delay:{.8 + i * .15:.2f}s"/>
{INTER7.path(label, x + 24, y + 42, 12, GOLD, ls=4)}
{ANTON.path(title.upper(), x + 24, y + 80, 26, WHITE, ls=1)}
{t}</g>""")
    save("about.svg", svg(W, h, "".join(body), INTRO_CSS, "Hi, I'm Marjan. " + intro))


# ---------------------------------------------------------------- stats (odometer)

def stats():
    h = 180
    items = [("25", "+", "CLIENT PROJECTS"), ("4.9", "star", "RATING ON FIVERR"), ("4", "", "OWN BLUEPRINTS"),
             ("100", "%", "AVAILABLE")]
    size, base = 66, 100
    cap = ANTON.cap * size
    step = cap + 34
    body = [frame(W, h, 5, glow=False)]
    body.append(f'<defs><clipPath id="d0"><rect x="0" y="{num(base - cap - 8)}" width="{W}" height="{num(cap + 16)}"/></clipPath></defs>')
    colw = W / 4
    k = 0
    for i, (val, extra, label) in enumerate(items):
        cx = colw * i + colw / 2
        if i:
            body.append(f'<rect x="{num(colw * i)}" y="40" width="1" height="{h - 80}" fill="{LINE}"/>')
        ew = 0
        if extra in ("+", "%"):
            ew = ANTON.width(extra, size) + 2
        elif extra == "star":
            ew = 34
        tw = ANTON.width(val, size, 2) + ew
        x = cx - tw / 2
        for ch in val:
            cw = ANTON.width(ch, size)
            if ch.isdigit():
                t = int(ch)
                final = -(10 + t) * step
                digits = "".join(ANTON.path(str(j % 10), x + cw / 2, base + j * step, size, WHITE, anchor="middle")
                                 for j in range(10 + t + 1))
                dur = 1.6 + k * 0.18
                body.append(f'<g clip-path="url(#d0)"><g class="a roll" style="transform:translateY({num(final)}px);'
                            f'animation-duration:{dur:.2f}s;animation-delay:{.2 + i * .12:.2f}s">{digits}</g></g>')
                k += 1
            else:
                body.append(ANTON.path(ch, x, base, size, WHITE))
            x += cw + 2
        if extra in ("+", "%"):
            body.append(f'<g class="a pop" style="animation-delay:{2.2 + i * .1:.2f}s">{ANTON.path(extra, x, base, size, GOLD)}</g>')
        elif extra == "star":
            body.append(f'<g class="a pop" style="animation-delay:2.3s">{star(x + 17, base - cap + 14, 14, GOLD)}</g>')
        body.append(f'<g class="a up" style="animation-delay:{.5 + i * .12:.2f}s">{INTER7.path(label, cx, base + 36, 12, MUTED, ls=3, anchor="middle")}</g>')
    css = INTRO_CSS + f"""
.roll{{animation-name:roll;animation-timing-function:cubic-bezier(.15,.85,.25,1);animation-fill-mode:both}}
@keyframes roll{{from{{transform:translateY(0)}}}}
.pop{{transform-box:fill-box;transform-origin:center;animation:pop .6s cubic-bezier(.3,1.6,.5,1) both}}
@keyframes pop{{from{{transform:scale(0);opacity:0}}}}"""
    save("stats.svg", svg(W, h, "".join(body), css, "25+ client projects, 4.9 rating on Fiverr, 4 own blueprints, 100% available"))


# ---------------------------------------------------------------- Feria (featured)

def feria():
    h = 480
    img = jpeg(PROJECTS / "feria.jpg", 1200, 800, quality=80)
    x0 = 676
    body = [frame(W, h, 1)]
    body.append(f"""<defs><clipPath id="im"><rect x="28" y="40" width="600" height="400" rx="14"/></clipPath></defs>
<g class="a up"><g clip-path="url(#im)"><rect x="28" y="40" width="600" height="400" fill="#000"/>
<image class="kb" href="{img}" x="28" y="40" width="600" height="400"/></g>
<rect x="28" y="40" width="600" height="400" rx="14" stroke="{LINE}"/></g>""")
    p1, w1 = pill(x0, 40, "OPEN SOURCE · MIT", GOLD, "#5a4a1e", "#0B0B0B", 11, 3, INTER7, 28)
    live = INTER7.path("LIVE", x0 + w1 + 34, 58.2, 11, TEXT, ls=3)
    body.append(f'<g class="a up" style="animation-delay:.15s">{p1}<circle class="pulse" cx="{num(x0 + w1 + 22)}" cy="54" r="4" fill="#3DDC84"/>'
                f'<circle cx="{num(x0 + w1 + 22)}" cy="54" r="4" fill="#3DDC84"/>{live}</g>')
    body.append(f'<g class="a up" style="animation-delay:.25s">{ANTON.path("FERIA", x0, 140, 64, WHITE, ls=2)}</g>')
    body.append(f'<g class="a up" style="animation-delay:.35s">{INTER6.path("Swiss bridge-day planner, free for everyone", x0, 176, 18, GOLD)}</g>')
    desc = ("Pick your canton and how many vacation days you have, and it shows which days to take off for the longest "
            "breaks around the holidays. All 26 cantons with their regional holidays, in German, French, Italian and "
            "Romansh, an optimizer checked against brute force, calendar export.")
    for i, ln in enumerate(INTER5.wrap(desc, 15.5, W - x0 - 40)):
        body.append(f'<g class="a up" style="animation-delay:{.4 + i * .06:.2f}s">{INTER5.path(ln, x0, 214 + i * 24, 15.5, TEXT)}</g>')
    # mini calendar: holiday Thursday, take Friday off, get four days
    cy = 336
    days = ["MO", "TU", "WE", "TH", "FR", "SA", "SU"]
    cal = []
    for i, d in enumerate(days):
        x = x0 + i * 42
        if d == "TH":
            cal.append(f'<rect x="{x}" y="{cy}" width="36" height="36" rx="8" fill="#2a2412" stroke="{GOLD}"/>')
            col = GOLD
        elif d == "FR":
            cal.append(f'<rect x="{x}" y="{cy}" width="36" height="36" rx="8" fill="#111" stroke="#3a3a3a" stroke-dasharray="3 3"/>'
                       f'<rect class="a takeoff" x="{x}" y="{cy}" width="36" height="36" rx="8" fill="{GOLD}"/>')
            col = None
        elif d in ("SA", "SU"):
            cal.append(f'<rect x="{x}" y="{cy}" width="36" height="36" rx="8" fill="#1a1a1a" stroke="#2e2e2e"/>')
            col = "#9a9a9a"
        else:
            cal.append(f'<rect x="{x}" y="{cy}" width="36" height="36" rx="8" fill="#0d0d0d" stroke="{LINE}"/>')
            col = "#5a5a5a"
        if col:
            cal.append(INTER7.path(d, x + 18, cy + 22, 11, col, ls=.5, anchor="middle"))
        else:
            cal.append(f'<g class="a frtxt">{INTER7.path(d, x + 18, cy + 22, 11, "#0B0B0B", ls=.5, anchor="middle")}</g>'
                       f'<g class="a frtxt2">{INTER7.path(d, x + 18, cy + 22, 11, "#5a5a5a", ls=.5, anchor="middle")}</g>')
    bx1, bx2 = x0 + 3 * 42, x0 + 6 * 42 + 36
    cal.append(f'<path class="a bracket" d="M{bx1} {cy - 6}V{cy - 12}H{bx2}V{cy - 6}" stroke="{GOLD}" stroke-width="1.5" pathLength="1" fill="none"/>')
    lx = x0 + 7 * 42 + 10
    lab = (INTER7.path("1 DAY OFF", lx, cy + 15, 12, WHITE, ls=2) + arrow(lx + INTER7.width("1 DAY OFF", 12, 2) + 8, cy + 10.5, 16, GOLD, 2)
           + INTER7.path("4 DAYS FREE", lx + INTER7.width("1 DAY OFF", 12, 2) + 32, cy + 15, 12, GOLD, ls=2))
    cal.append(f'<g class="a callabel">{lab}</g>')
    cal.append(f'<g class="a callabel">{INTER5.path("Holiday on Thursday, bridge on Friday", lx, cy + 33, 12, MUTED)}</g>')
    body.append(f'<g class="a up" style="animation-delay:.6s">{"".join(cal)}</g>')
    tx = x0
    tags = []
    for t in ["Astro", "React", "TypeScript", "Tailwind", "348 static pages"]:
        p, pw = pill(tx, 410, t, TEXT, "#333", "#0B0B0B", 12, .3, INTER6, 28)
        tags.append(p)
        tx += pw + 8
    body.append(f'<g class="a up" style="animation-delay:.7s">{"".join(tags)}</g>')
    css = INTRO_CSS + """
.takeoff{transform-box:fill-box;transform-origin:center;animation:takeoff 6s cubic-bezier(.3,1.5,.5,1) 1.2s infinite both}
@keyframes takeoff{0%,8%{transform:scale(0)}16%,88%{transform:scale(1)}96%,100%{transform:scale(0)}}
.frtxt{animation:frtxt 6s steps(1) 1.2s infinite both}
@keyframes frtxt{0%{opacity:0}12%{opacity:1}92%,100%{opacity:0}}
.frtxt2{animation:frtxt2 6s steps(1) 1.2s infinite both}
@keyframes frtxt2{0%{opacity:1}12%{opacity:0}92%,100%{opacity:1}}
.bracket{stroke-dasharray:1;animation:bracket 6s ease-out 1.2s infinite both}
@keyframes bracket{0%,18%{stroke-dashoffset:1}30%,88%{stroke-dashoffset:0;opacity:1}96%,100%{stroke-dashoffset:0;opacity:0}}
.callabel{animation:callabel 6s ease-out 1.2s infinite both}
@keyframes callabel{0%,26%{opacity:0;transform:translateX(-8px)}34%,88%{opacity:1;transform:none}96%,100%{opacity:0}}"""
    save("feria.svg", svg(W, h, "".join(body), css, "Feria: free Swiss bridge-day planner, open source"))


# ---------------------------------------------------------------- Clavis (featured)

def clavis():
    h = 480
    img = jpeg(PROJECTS / "clavis.jpg", 1200, 800, quality=80)
    x0 = 676
    body = [frame(W, h, 1)]
    body.append(f"""<defs><clipPath id="im"><rect x="28" y="40" width="600" height="400" rx="14"/></clipPath></defs>
<g class="a up"><g clip-path="url(#im)"><rect x="28" y="40" width="600" height="400" fill="#000"/>
<image class="kb" href="{img}" x="28" y="40" width="600" height="400"/></g>
<rect x="28" y="40" width="600" height="400" rx="14" stroke="{LINE}"/></g>""")
    p1, w1 = pill(x0, 40, "OPEN SOURCE · MIT", GOLD, "#5a4a1e", "#0B0B0B", 11, 3, INTER7, 28)
    live = INTER7.path("LIVE", x0 + w1 + 34, 58.2, 11, TEXT, ls=3)
    body.append(f'<g class="a up" style="animation-delay:.15s">{p1}<circle class="pulse" cx="{num(x0 + w1 + 22)}" cy="54" r="4" fill="#3DDC84"/>'
                f'<circle cx="{num(x0 + w1 + 22)}" cy="54" r="4" fill="#3DDC84"/>{live}</g>')
    body.append(f'<g class="a up" style="animation-delay:.25s">{ANTON.path("CLAVIS", x0, 140, 64, WHITE, ls=2)}</g>')
    body.append(f'<g class="a up" style="animation-delay:.35s">{INTER6.path("Swiss lease termination planner, free for everyone", x0, 176, 18, GOLD)}</g>')
    desc = ("Enter what your lease says and it shows the earliest day you can move out, the last day your letter has to "
            "arrive and when to post it, with weekends and cantonal holidays. Writes the termination letter too. All "
            "26 cantons, four languages.")
    for i, ln in enumerate(INTER5.wrap(desc, 15.5, W - x0 - 40)):
        body.append(f'<g class="a up" style="animation-delay:{.4 + i * .06:.2f}s">{INTER5.path(ln, x0, 214 + i * 24, 15.5, TEXT)}</g>')
    # the way to the end of the lease: post, arrive, notice period, move out
    cy = 340
    gap = 108
    steps = [("POST BY", "TUE 29 DEC", GOLD, False), ("ARRIVES BY", "THU 31 DEC", "#E5484D", False),
             ("NOTICE", "3 MONTHS", "#9a9a9a", True), ("MOVE OUT", "WED 31 MAR", "#3DDC84", False)]
    line = []
    line.append(f'<path d="M{x0 + 9} {cy}H{x0 + 3 * gap + 9}" stroke="#2e2e2e" stroke-width="2"/>')
    line.append(f'<path class="a track" d="M{x0 + 9} {cy}H{x0 + 3 * gap + 9}" stroke="{GOLD}" stroke-width="2" pathLength="1" fill="none"/>')
    for i, (label, value, color, ring) in enumerate(steps):
        x = x0 + i * gap + 9
        dot = (f'<circle cx="{x}" cy="{cy}" r="8" fill="#0B0B0B" stroke="{color}" stroke-width="2.5"/>' if ring
               else f'<circle cx="{x}" cy="{cy}" r="9" fill="{color}"/>')
        line.append(f'<circle cx="{x}" cy="{cy}" r="9" fill="#0d0d0d" stroke="#2e2e2e"/>')
        line.append(f'<g class="a step s{i}">{dot}</g>')
        line.append(f'<g class="a steptxt s{i}">{INTER7.path(label, x - 9, cy + 30, 10.5, MUTED, ls=1.5)}'
                    f'{INTER7.path(value, x - 9, cy + 48, 12.5, WHITE, ls=.5)}</g>')
    body.append(f'<g class="a up" style="animation-delay:.6s">{"".join(line)}</g>')
    tx = x0
    tags = []
    for t in ["Astro", "React", "TypeScript", "Tailwind", "128 static pages"]:
        p, pw = pill(tx, 410, t, TEXT, "#333", "#0B0B0B", 12, .3, INTER6, 28)
        tags.append(p)
        tx += pw + 8
    body.append(f'<g class="a up" style="animation-delay:.7s">{"".join(tags)}</g>')
    delays = "".join(
        f".s{i}{{animation-delay:{1.2 + i * .5:.1f}s}}" for i in range(4))
    css = INTRO_CSS + """
.track{stroke-dasharray:1;animation:track 7s linear 1.2s infinite both}
@keyframes track{0%{stroke-dashoffset:1}22%,88%{stroke-dashoffset:0;opacity:1}96%,100%{stroke-dashoffset:0;opacity:0}}
.step{transform-box:fill-box;transform-origin:center;animation:step 7s cubic-bezier(.3,1.5,.5,1) infinite both}
@keyframes step{0%{transform:scale(0)}6%,80%{transform:scale(1)}88%,100%{transform:scale(0)}}
.steptxt{animation:steptxt 7s ease-out infinite both}
@keyframes steptxt{0%{opacity:0;transform:translateY(6px)}6%,80%{opacity:1;transform:none}88%,100%{opacity:0}}
""" + delays
    save("clavis.svg", svg(W, h, "".join(body), css, "Clavis: free Swiss lease termination planner, open source"))


# ---------------------------------------------------------------- work cards

WORK = [
    ("logoo", "LOGOO", "CLIENT",
     "Marketplace for the Swiss construction industry with three roles, Stripe and QR bill payments and a map of all "
     "26 cantons. Rebuilt while live on my .NET and React blueprints, with 170 automated tests and two minutes of downtime.",
     [".NET", "React", "Stripe"]),
    ("bkps", "BKP MEMBER PLATFORM", "RESCUE",
     "A Swiss party's platform that around 10 developers had left broken. Audited it, fixed around 35 issues at the "
     "root, closed the security gaps and built an eight-level role system. Live on bkps.ch.",
     ["Angular", "Node.js", "MongoDB"]),
    ("averon-gold", "AVERON GOLD", "CLIENT",
     "E-commerce for gold coins and precious metals: a premium, trust-first look with customer accounts and secure "
     "checkout.",
     ["Shopify", "E-commerce"]),
    ("stern7", "STERN7", "CLIENT",
     "Cinematic portfolio for a film producer that replaced an outdated WordPress site with a fast static build: film "
     "showcase, photo grid and a scroll-driven homepage.",
     ["Custom build", "Film"]),
    ("siteroast", "SITEROAST", "OWN PRODUCT",
     "My own audit tool: crawls a small business website, runs 67 checks in 8 categories and streams a prioritized "
     "action plan in real time.",
     ["SaaS", "AI", "WebSocket"]),
    ("vaultora", "VAULTORA", "OWN PRODUCT",
     "My own stock footage platform: browse and preview with watermarked playback, subscribers get clean, "
     "high-resolution footage cleared for commercial use.",
     ["SaaS", "Video"]),
]


def cards():
    w, h = 640, 632
    for n, (slug, title, cat, desc, tags) in enumerate(WORK, 1):
        img = jpeg(PROJECTS / f"{slug}.jpg", 1192, 794, quality=76)
        body = [frame(w, h, n * 1.7)]
        body.append(f"""<defs><clipPath id="im"><rect x="22" y="22" width="596" height="397" rx="12"/></clipPath></defs>
<g clip-path="url(#im)"><rect x="22" y="22" width="596" height="397" fill="#000"/><image class="kb" href="{img}" x="22" y="22" width="596" height="397" style="animation-delay:-{n * 3}s"/></g>
<rect x="22" y="22" width="596" height="397" rx="12" stroke="{LINE}"/>""")
        cp, _ = pill(38, 38, cat, GOLD, "#5a4a1e", "#000", 11, 3, INTER7, 28)
        body.append(f'<g class="a up" style="animation-delay:.2s">{cp}</g>')
        idx = f"{n:02d}"
        body.append(f'<g class="a up" style="animation-delay:.25s">{ANTON.path(title, 30, 478, 32, WHITE, ls=1)}'
                    f'<path class="a outline" d="{ANTON.d(idx, 610, 478, 32, ls=1, anchor="end")}" pathLength="1" stroke="{GOLD}" stroke-width="1" fill="none"/></g>')
        for i, ln in enumerate(INTER5.wrap(desc, 15, 580)[:3]):
            body.append(f'<g class="a up" style="animation-delay:{.32 + i * .05:.2f}s">{INTER5.path(ln, 30, 510 + i * 23, 15, TEXT)}</g>')
        tx = 30
        tg = []
        for t in tags:
            p, pw = pill(tx, 578, t, TEXT, "#333", "#0B0B0B", 12, .3)
            tg.append(p)
            tx += pw + 8
        cs = "CASE STUDY"
        cw = INTER7.width(cs, 12, 3)
        tg.append(INTER7.path(cs, 610 - 26 - cw, 595.4, 12, GOLD, ls=3))
        tg.append(f'<g class="nudge">{arrow(610 - 18, 591, 16, GOLD, 2)}</g>')
        body.append(f'<g class="a up" style="animation-delay:.5s">{"".join(tg)}</g>')
        css = INTRO_CSS + """
.outline{stroke-dasharray:1;animation:outline 2s ease-out .6s both}
@keyframes outline{from{stroke-dashoffset:1}}"""
        save(f"work-{slug}.svg", svg(w, h, "".join(body), css, f"{title.title()}: {desc}"))


# ---------------------------------------------------------------- stack

def stack():
    h = 300
    groups = [("FRONTEND", [("react", "React"), ("angular", "Angular"), ("typescript", "TypeScript"), ("tailwindcss", "Tailwind")]),
              ("BACKEND", [("dotnet", ".NET / C#"), ("springboot", "Spring Boot"), ("nodedotjs", "Node.js")]),
              ("DATA", [("postgresql", "PostgreSQL"), ("mongodb", "MongoDB")]),
              ("DEVOPS", [("docker", "Docker"), ("githubactions", "GitHub Actions"), ("linux", "Linux"), ("nginx", "Nginx")])]
    fr = [4.2, 3.5, 2.6, 4.6]
    avail = W - 2 * 30 - 3 * 14
    x = 30
    body = [f'<rect width="{W}" height="{h}" rx="20" fill="#050505"/>',
            f'<defs><radialGradient id="sg" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="{GOLD}" stop-opacity=".1"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>'
            f'<filter id="ig" x="-50%" y="-50%" width="200%" height="200%"><feDropShadow dx="0" dy="0" stdDeviation="6" flood-color="{GOLD}" flood-opacity=".35"/></filter>'
            f'<linearGradient id="sweep" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset=".5" stop-color="{GOLD}" stop-opacity=".09"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>'
            f'<clipPath id="sc"><rect width="{W}" height="{h}" rx="20"/></clipPath></defs>',
            f'<rect width="{W}" height="{h}" rx="20" fill="url(#sg)"/>']
    n = 0
    total = sum(len(g[1]) for g in groups)
    for gi, (label, items) in enumerate(groups):
        gw = avail * fr[gi] / sum(fr)
        y0, gh = 30, h - 60
        body.append(f'<g class="a up" style="animation-delay:{gi * .1:.2f}s">'
                    f'<rect x="{num(x)}" y="{y0}" width="{num(gw)}" height="{gh}" rx="14" fill="{CARD}" stroke="{LINE}"/>'
                    f'<rect class="a edge" x="{num(x + 12)}" y="{y0}" width="{num(gw - 24)}" height="2.5" fill="{GOLD}" style="animation-delay:{.3 + gi * .1:.2f}s"/>'
                    + INTER7.path(label, x + 22, y0 + 38, 13, GOLD, ls=4) + "</g>")
        slot = gw / len(items)
        for ii, (ico, name) in enumerate(items):
            cx = x + slot * ii + slot / 2
            icy = 152
            d = icon_d(ico)
            body.append(f'<g class="a pop" style="animation-delay:{.4 + n * .06:.2f}s"><g transform="translate({num(cx - 24)} {icy - 24}) scale(2)">'
                        f'<g class="a ic" style="animation-delay:{2 + n * (4.5 / total):.2f}s" filter="url(#ig)"><path d="{d}"/></g></g>'
                        + INTER6.path(name, cx, 216, 13, TEXT, ls=.4, anchor="middle") + "</g>")
            n += 1
        x += gw + 14
    body.append(f'<g clip-path="url(#sc)"><rect class="a sweep" x="-300" y="0" width="300" height="{h}" fill="url(#sweep)"/></g>')
    body.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" rx="20" stroke="{LINE}"/>')
    css = INTRO_CSS + f"""
.pop{{animation:popf .7s {EASE} both}}
@keyframes popf{{from{{opacity:0;transform:translateY(14px)}}}}
.ic{{fill:#fff;animation:ic 9s ease-in-out infinite both}}
@keyframes ic{{0%,14%,100%{{fill:#fff;transform:none}}6%{{fill:{GOLD};transform:translateY(-2px)}}}}
.sweep{{animation:sweep 9s ease-in-out 2s infinite both}}
@keyframes sweep{{0%{{transform:translateX(0)}}50%,100%{{transform:translateX({W + 300}px)}}}}"""
    save("stack.svg", svg(W, h, "".join(body), css,
                          "Frontend: React, Angular, TypeScript, Tailwind. Backend: .NET and C#, Spring Boot, Node.js. "
                          "Data: PostgreSQL, MongoDB. DevOps: Docker, GitHub Actions, Linux, Nginx."))


# ---------------------------------------------------------------- how I work (terminal + three points)

def how():
    h = 430
    T = 15.0
    body = [frame(W, h, 3)]
    tx, ty, tw, th = 28, 28, 640, h - 56
    body.append(f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="14" fill="#0A0A0A" stroke="{LINE}"/>'
                f'<path d="M{tx} {ty + 38}H{tx + tw}" stroke="{LINE}"/>'
                + "".join(f'<circle cx="{tx + 22 + i * 16}" cy="{ty + 19}" r="5" fill="{c}"/>' for i, c in enumerate(["#3a3a3a", "#3a3a3a", GOLD]))
                + INTER6.path("create-vekon", tx + tw / 2, ty + 23.5, 12, MUTED, ls=1, anchor="middle"))
    fs, lh = 15, 33
    adv = MONO.width("a", fs)
    x0, y0 = tx + 24, ty + 82
    prompt = "~/projects $ "
    cmd = "npx github:vekon-studio/create-vekon client-app"
    px = x0 + MONO.width(prompt, fs)
    cmdw = MONO.width(cmd, fs)
    lines = []
    lines.append(MONO7.path("~/projects", x0, y0, fs, GOLD) + MONO.path(" $ ", x0 + MONO.width("~/projects", fs), y0, fs, MUTED)
                 + MONO.path(cmd, px, y0, fs, WHITE))

    out = [("q", "Stack", "React"), ("q", "Title", "Client App"), ("c", "blueprint-react downloaded"),
           ("c", "questions applied, setup ran"), ("c", "installed, checks passed"), ("c", "first commit"),
           ("r", "Ready. Same structure as every project.")]
    appear = [3.0, 3.7, 4.5, 5.1, 5.9, 6.6, 7.3]
    css_lines = []
    for i, item in enumerate(out):
        y = y0 + (i + 1) * lh + (10 if i >= 2 else 0) + (10 if i == 6 else 0)
        if item[0] == "q":
            g = (MONO7.path("?", x0, y, fs, GOLD) + MONO.path(item[1], x0 + adv * 2, y, fs, TEXT)
                 + MONO.path("›", x0 + adv * 10, y, fs, MUTED) + MONO.path(item[2], x0 + adv * 12, y, fs, WHITE))
        elif item[0] == "c":
            g = check(x0, y - 12, 14, GOLD, 2.2) + MONO.path(item[1], x0 + adv * 2.6, y, fs, TEXT)
        else:
            g = (arrow(x0, y - 5, 13, GOLD, 2.2) + MONO7.path(item[1], x0 + adv * 2.6, y, fs, GOLD)
                 + f'<rect class="blink" x="{num(x0 + adv * (2.6 + len(item[1]) + 1))}" y="{y - 13}" width="{num(adv)}" height="17" fill="{GOLD}"/>')
        p = appear[i] / T * 100
        lines.append(f'<g class="a L{i}">{g}</g>')
        css_lines.append(f"@keyframes L{i}{{0%,{p:.1f}%{{opacity:0;transform:translateY(6px)}}{p + 2:.1f}%,93%{{opacity:1;transform:none}}96%,100%{{opacity:0}}}}"
                         f".L{i}{{animation:L{i} {T}s {EASE} infinite both}}")
    a, b = 0.6 / T * 100, 2.5 / T * 100
    mover = (f'<g class="a mover" style="transform:translateX({num(cmdw)}px)">'
             f'<rect x="{num(px)}" y="{y0 - 16}" width="{num(cmdw + 20)}" height="22" fill="#0A0A0A"/>'
             f'<rect class="a cur" x="{num(px)}" y="{y0 - 13}" width="{num(adv)}" height="17" fill="{GOLD}"/></g>')
    body.append(f'<defs><clipPath id="tc"><rect x="{tx + 1}" y="{ty + 39}" width="{tw - 2}" height="{th - 40}"/></clipPath></defs>'
                f'<g class="a term" clip-path="url(#tc)">{"".join(lines)}{mover}</g>')
    n = len(cmd)
    css = INTRO_CSS + "".join(css_lines) + f"""
.term{{animation:term {T}s linear infinite both}}
@keyframes term{{0%,93%{{opacity:1}}96%,100%{{opacity:0}}}}
.mover{{animation:mover {T}s linear infinite both}}
@keyframes mover{{0%,{a:.1f}%{{transform:translateX(0);animation-timing-function:steps({n},end)}}{b:.1f}%,100%{{transform:translateX({num(cmdw)}px)}}}}
.cur{{animation:cur {T}s steps(1) infinite both}}
@keyframes cur{{0%{{opacity:1}}2%{{opacity:0}}4%{{opacity:1}}{b + 1.5:.1f}%,100%{{opacity:0}}}}
.blink{{animation:blink 1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
.num{{stroke-dasharray:1;animation:numd 1.6s ease-out both}}
@keyframes numd{{from{{stroke-dashoffset:1;fill-opacity:0}}70%{{fill-opacity:0}}to{{stroke-dashoffset:0;fill-opacity:.12}}}}"""
    # right column
    pts = [("Same structure every time.",
            "Every project starts from my own blueprints for .NET, React, Angular and Spring Boot: one clean "
            "architecture, tests and CI from day one."),
           ("I host what I build.", "Docker, nginx and GitHub Actions on my own server, from staging to go-live."),
           ("Honest audits first.",
            "On rescue jobs I go through the whole codebase and give a clear verdict before I quote.")]
    rx = tx + tw + 40
    ry = 40
    for i, (t, d) in enumerate(pts):
        y = ry + i * 124
        nd = ANTON.d(f"0{i + 1}", rx, y + 52, 46, ls=1)
        dl = INTER5.wrap(d, 15, W - rx - 100 - 30)
        txt = "".join(INTER5.path(ln, rx + 76, y + 56 + j * 23, 15, TEXT) for j, ln in enumerate(dl))
        sep = f'<rect x="{rx}" y="{y + 112}" width="{W - rx - 30}" height="1" fill="{LINE}"/>' if i < 2 else ""
        body.append(f'<g class="a up" style="animation-delay:{.2 + i * .15:.2f}s">'
                    f'<path class="a num" style="animation-delay:{.4 + i * .25:.2f}s" d="{nd}" pathLength="1" stroke="{GOLD}" stroke-width="1.2" fill="{GOLD}"/>'
                    + INTER7.path(t, rx + 76, y + 28, 18, WHITE) + txt + sep + "</g>")
    save("how-i-work.svg", svg(W, h, "".join(body), css,
                               "How I work: every project starts from my own blueprints via create-vekon, I host what I "
                               "build, and rescue jobs start with an honest audit."))


# ---------------------------------------------------------------- footer

def footer():
    h = 250
    body = [frame(W, h, 4), f"<defs>{lion_symbol()}</defs>"]
    cx = W / 2
    for i in range(3):
        body.append(f'<circle class="a ring" cx="{cx}" cy="86" r="40" stroke="{GOLD}" stroke-width="1" style="animation-delay:{1.6 + i * 1.3:.1f}s"/>')
    lw = 76
    body.append(f'<use class="a lion" href="#lion" x="{cx - lw / 2}" y="36" width="{lw}" height="100" fill="{GOLD}" stroke="{GOLD}" stroke-width="10"/>')
    body.append(f'<g class="a up" style="animation-delay:1.1s">{ANTON.path("VEKON.STUDIO", cx, 186, 30, WHITE, ls=5, anchor="middle")}</g>')
    body.append(f'<g class="a up" style="animation-delay:1.3s">{INTER6.path("LYSS, SWITZERLAND · WEB APPS · RESCUES · HOSTING", cx, 216, 12, MUTED, ls=3, anchor="middle")}</g>')
    css = INTRO_CSS + f"""
.lion{{stroke-dasharray:1;animation:draw 2.2s ease-out .2s both,fillin .7s ease-out 1.8s both}}
@keyframes draw{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
@keyframes fillin{{from{{fill-opacity:0}}to{{fill-opacity:1;stroke-width:0}}}}
.ring{{transform-box:fill-box;transform-origin:center;animation:ring 3.9s ease-out infinite both}}
@keyframes ring{{from{{transform:scale(.6);opacity:.6}}to{{transform:scale(3.2);opacity:0}}}}"""
    save("footer.svg", svg(W, h, "".join(body), css, "vekon.studio, Lyss, Switzerland"))


# ---------------------------------------------------------------- buttons

def globe(x, y, c):
    return (f'<g stroke="{c}" stroke-width="1.6" fill="none"><circle cx="{x + 10}" cy="{y + 10}" r="9"/>'
            f'<ellipse cx="{x + 10}" cy="{y + 10}" rx="4" ry="9"/><path d="M{x + 1} {y + 10}H{x + 19}"/></g>')


def envelope(x, y, c):
    return (f'<g stroke="{c}" stroke-width="1.6" fill="none" stroke-linejoin="round"><rect x="{x}" y="{y + 3}" width="20" height="14" rx="2.5"/>'
            f'<path d="M{x + 1} {y + 4.5}L{x + 10} {y + 11}L{x + 19} {y + 4.5}"/></g>')


def linkedin(x, y, c):
    return (f'<rect x="{x}" y="{y}" width="20" height="20" rx="4" fill="{c}"/>'
            + INTER7.path("in", x + 10, y + 15, 13, "#0B0B0B", anchor="middle"))


def github(x, y, c):
    return f'<g transform="translate({x} {y}) scale({20 / 24})" fill="{c}"><path d="{icon_d("github")}"/></g>'


def buttons():
    h = 56
    specs = [("btn-vekon", "vekon.studio", None, True), ("btn-site", "marjantomev.com", globe, False),
             ("btn-linkedin", "LinkedIn", linkedin, False), ("btn-email", "info@vekon.studio", envelope, False),
             ("btn-feria", "Open Feria", None, True), ("btn-clavis", "Open Clavis", None, True),
             ("btn-code", "Code on GitHub", github, False)]
    for name, label, ico, gold in specs:
        tw = INTER7.width(label, 17, .2)
        icw = 30 if ico else 0
        arw = 28 if gold else 0
        w = round(24 + icw + tw + arw + 24)
        fg = "#0B0B0B" if gold else WHITE
        x = 24
        parts = []
        if ico:
            parts.append(ico(x, h / 2 - 10, GOLD))
            x += icw
        parts.append(INTER7.path(label, x, h / 2 + INTER7.cap * 17 / 2, 17, fg, ls=.2))
        if gold:
            parts.append(f'<g class="nudge">{arrow(x + tw + 12, h / 2, 15, fg, 2.2)}</g>')
        bg = (f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{(h - 1) / 2}" fill="{GOLD if gold else CARD}" '
              f'stroke="{GOLD if gold else "#3a3220"}"/>')
        shine = (f'<defs><clipPath id="bc"><rect width="{w}" height="{h}" rx="{h / 2}"/></clipPath>'
                 f'<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
                 f'<stop offset=".5" stop-color="#fff" stop-opacity="{.55 if gold else .12}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
                 f'<g clip-path="url(#bc)"><g transform="skewX(-20)"><rect class="a shine" x="-90" y="0" width="70" height="{h}" fill="url(#sh)"/></g></g>')
        css = INTRO_CSS + f"""
.shine{{animation:shine {6 if gold else 8}s ease-in-out {1 if gold else 2.5}s infinite both}}
@keyframes shine{{0%{{transform:translateX(0)}}30%,100%{{transform:translateX({w + 180}px)}}}}"""
        save(f"{name}.svg", svg(w, h, bg + "".join(parts) + shine, css, label))


if __name__ == "__main__":
    titles()
    about()
    stats()
    feria()
    clavis()
    cards()
    stack()
    how()
    footer()
    buttons()

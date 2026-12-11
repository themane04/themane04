"""Animated header: the banner, but alive. Lion draws itself, headline rises, BROKEN ONES glitches and gets fixed."""

import random

from lib import (ANTON, ASSETS, EASE, GOLD, INTER6, INTER7, LINE, TEXT, WHITE, CARD, jpeg, lion_symbol, save, svg)

W, H = 1280, 420


def build():
    rnd = random.Random(7)
    k_base = 123
    l1, l2 = 216.7, 283.7
    s_base = 336

    kicker = INTER7.path("MARJAN TOMEV · FULL-STACK DEVELOPER · SWITZERLAND", 128, k_base, 14, GOLD, ls=3)
    line1 = ANTON.d("I BUILD WEB APPS", 72, l1, 66, ls=1)
    line2 = ANTON.d("AND RESCUE BROKEN ONES.", 72, l2, 66, ls=1)
    w2 = ANTON.width("AND RESCUE BROKEN ONES.", 66, 1)
    stack_txt = ".NET · ANGULAR · REACT · SPRING BOOT"
    stack = INTER6.path(stack_txt, 72, s_base, 18, TEXT, ls=2)
    sw = INTER6.width(stack_txt, 18, 2)
    dot_x = 72 + sw + 16
    url = INTER7.path("vekon.studio", dot_x + 16, s_base, 19, GOLD, ls=1)

    # twinkling gold points on grid crossings, left half only
    twinkles = []
    for i in range(14):
        x = 40 * rnd.randint(1, 20)
        y = 40 * rnd.randint(1, 9)
        twinkles.append(f'<circle class="a tw" cx="{x}" cy="{y}" r="1.6" fill="{GOLD}" '
                        f'style="animation-delay:{rnd.uniform(0, 6):.2f}s;animation-duration:{rnd.uniform(3, 6):.2f}s"/>')

    # fanned browser windows with real work
    wins = []
    specs = [("averon", 860, 58, -6, 0.5, 7.0), ("stern7", 944, 186, 4, 0.7, 8.5), ("logoo", 990, 96, -2, 0.9, 7.8)]
    for i, (name, x, y, rot, delay, dur) in enumerate(specs):
        img = jpeg(ASSETS / "screens" / f"{name}.jpg", 600, 375, quality=78)
        wins.append(f"""
<g transform="translate({x + 150} {y + 105}) rotate({rot}) translate(-150 -105)">
 <g class="a win-in" style="animation-delay:{delay}s">
  <g class="a float" style="animation-duration:{dur}s;animation-delay:-{i * 2.3:.1f}s">
   <rect x="0" y="0" width="300" height="210" rx="10" fill="{CARD}" stroke="{LINE}" filter="url(#shadow)"/>
   <g clip-path="url(#winclip)">
    <rect x="0" y="0" width="300" height="3" fill="{GOLD}"/>
    <circle cx="14" cy="13" r="3.5" fill="{LINE}"/><circle cx="25" cy="13" r="3.5" fill="{LINE}"/><circle cx="36" cy="13" r="3.5" fill="{LINE}"/>
    <image href="{img}" x="0" y="22" width="300" height="188" preserveAspectRatio="xMidYMin slice"/>
    <rect class="a sheen" x="-200" y="0" width="120" height="210" fill="url(#sheen)" style="animation-delay:{2 + i * 0.6:.1f}s"/>
   </g>
  </g>
 </g>
</g>""")

    body = f"""
<defs>
 <clipPath id="card"><rect width="{W}" height="{H}" rx="20"/></clipPath>
 <clipPath id="winclip"><rect width="300" height="210" rx="10"/></clipPath>
 <clipPath id="c1"><rect x="60" y="150" width="760" height="76"/></clipPath>
 <clipPath id="c2"><rect x="40" y="217" width="800" height="78"/></clipPath>
 <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" stroke="{LINE}"/></pattern>
 <radialGradient id="glow" cx=".34" cy=".5" r=".55"><stop offset="0" stop-color="{GOLD}" stop-opacity=".2"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
 <radialGradient id="gm" cx=".38" cy=".5" r=".6"><stop offset=".1" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>
 <mask id="gridmask"><rect width="{W}" height="{H}" fill="url(#gm)"/></mask>
 <linearGradient id="shimmer" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="500" y2="0">
  <stop offset="0" stop-color="{GOLD}"/><stop offset=".42" stop-color="{GOLD}"/><stop offset=".5" stop-color="#FFF3CC"/>
  <stop offset=".58" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD}"/>
  <animateTransform attributeName="gradientTransform" type="translate" values="-700 0;1100 0;1100 0" keyTimes="0;.45;1" dur="5s" begin="1.6s" repeatCount="indefinite"/>
 </linearGradient>
 <linearGradient id="sheen" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
 <linearGradient id="scan" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset=".4" stop-color="{GOLD}" stop-opacity=".55"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>
 <linearGradient id="trail" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{GOLD}" stop-opacity=".09"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>
 <filter id="shadow" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="22" stdDeviation="20" flood-color="#000" flood-opacity=".75"/></filter>
 <filter id="lionglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 {lion_symbol()}
</defs>
<g clip-path="url(#card)">
 <rect width="{W}" height="{H}" fill="#000"/>
 <rect class="a breathe" width="{W}" height="{H}" fill="url(#glow)"/>
 <g mask="url(#gridmask)" opacity=".55"><rect class="a drift" x="-40" y="-40" width="{W + 80}" height="{H + 80}" fill="url(#grid)"/></g>
 {''.join(twinkles)}
 <g class="a scan"><rect x="0" y="-60" width="{W}" height="60" fill="url(#trail)"/><rect x="0" y="0" width="{W}" height="1.5" fill="url(#scan)"/></g>
 <use href="#lion" x="-60" y="-80" width="330" height="432" fill="{GOLD}" opacity=".06"/>

 <use class="a lion-draw" href="#lion" x="72" y="90" width="43" height="56" fill="{GOLD}" stroke="{GOLD}" stroke-width="12" filter="url(#lionglow)"/>
 <g class="a fade-r" style="animation-delay:.35s">{kicker}</g>

 <g clip-path="url(#c1)"><g class="a rise" style="animation-delay:.55s"><path d="{line1}" fill="{WHITE}"/></g></g>
 <g clip-path="url(#c2)"><g class="a rise" style="animation-delay:.75s">
  <g class="a gl-r" style="animation-delay:1.35s"><path d="{line2}" fill="#FF2D55"/></g>
  <g class="a gl-c" style="animation-delay:1.35s"><path d="{line2}" fill="#2DE2FF"/></g>
  <g class="a gl-m" style="animation-delay:1.35s"><path d="{line2}" fill="url(#shimmer)"/></g>
 </g></g>
 <rect class="a underline" x="72" y="{l2 + 12}" width="{w2:.0f}" height="3" rx="1.5" fill="{GOLD}" style="animation-delay:1.9s"/>

 <g class="a fade-up" style="animation-delay:1.25s">
  {stack}
  <circle class="a pulse" cx="{dot_x:.1f}" cy="{s_base - 6.5}" r="3.5" fill="{GOLD}"/>
  {url}
 </g>
 {''.join(wins)}
 <rect width="{W}" height="{H}" rx="20" stroke="{LINE}" fill="none"/>
</g>"""

    css = f"""
.breathe{{animation:breathe 7s ease-in-out infinite}}
@keyframes breathe{{50%{{opacity:.55}}}}
.drift{{animation:drift 10s linear infinite}}
@keyframes drift{{to{{transform:translate(40px,40px)}}}}
.tw{{opacity:0;animation:tw 4s ease-in-out infinite}}
@keyframes tw{{0%,100%{{opacity:0}}50%{{opacity:.9}}}}
.scan{{animation:scan 6s linear 2s infinite both}}
@keyframes scan{{0%{{transform:translateY(-10px);opacity:0}}5%{{opacity:1}}70%{{transform:translateY({H + 70}px);opacity:1}}100%{{transform:translateY({H + 70}px);opacity:0}}}}
.lion-draw{{stroke-dasharray:1;animation:draw 1.8s ease-out .1s both,fillin .6s ease-out 1.3s both}}
@keyframes draw{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
@keyframes fillin{{from{{fill-opacity:0}}to{{fill-opacity:1;stroke-width:0}}}}
.fade-r{{animation:fade-r .8s {EASE} both}}
@keyframes fade-r{{from{{opacity:0;transform:translateX(-24px)}}}}
.fade-up{{animation:fade-up .8s {EASE} both}}
@keyframes fade-up{{from{{opacity:0;transform:translateY(14px)}}}}
.rise{{animation:rise 1s {EASE} both}}
@keyframes rise{{from{{transform:translateY(84px)}}}}
.gl-r,.gl-c{{opacity:0}}
.gl-r{{animation:gl-r 9s steps(1) infinite}}
.gl-c{{animation:gl-c 9s steps(1) infinite}}
.gl-m{{animation:gl-m 9s steps(1) infinite;transform-box:fill-box;transform-origin:center}}
@keyframes gl-r{{0%{{opacity:.9;transform:translate(-7px,2px)}}1.2%{{transform:translate(5px,-3px)}}2.4%{{transform:translate(-3px,0)}}3.6%{{transform:translate(8px,1px)}}4.8%,100%{{opacity:0;transform:none}}}}
@keyframes gl-c{{0%{{opacity:.9;transform:translate(6px,-2px)}}1.2%{{transform:translate(-6px,2px)}}2.4%{{transform:translate(4px,0)}}3.6%{{transform:translate(-8px,-1px)}}4.8%,100%{{opacity:0;transform:none}}}}
@keyframes gl-m{{0%{{transform:translate(4px,0) skewX(-10deg)}}1.2%{{transform:translate(-5px,0) skewX(6deg)}}2.4%{{transform:translate(2px,0)}}3.6%{{transform:translate(-3px,0) skewX(-4deg)}}4.8%,100%{{transform:none}}}}
.underline{{transform-box:fill-box;transform-origin:left;animation:underline 9s {EASE} infinite both}}
@keyframes underline{{0%{{transform:scaleX(0);opacity:1}}6%{{transform:scaleX(1);opacity:1}}40%{{transform:scaleX(1);opacity:.0}}100%{{transform:scaleX(1);opacity:0}}}}
.pulse{{transform-box:fill-box;transform-origin:center;animation:pulse 2s ease-in-out infinite}}
@keyframes pulse{{50%{{transform:scale(1.7);opacity:.5}}}}
.win-in{{animation:win-in 1.1s {EASE} both}}
@keyframes win-in{{from{{opacity:0;transform:translate(120px,30px)}}}}
.float{{animation:float 7s ease-in-out infinite}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-9px)}}}}
.sheen{{animation:sheen 7s ease-in-out infinite}}
@keyframes sheen{{0%{{transform:translateX(0)}}25%,100%{{transform:translateX(560px)}}}}
"""
    save("header.svg", svg(W, H, body, css, "Marjan Tomev, full-stack developer from Switzerland. I build web apps and rescue broken ones."))


if __name__ == "__main__":
    build()

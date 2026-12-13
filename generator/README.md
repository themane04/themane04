# Profile README generator

Every image in the profile README is an animated SVG built by these scripts. GitHub doesn't allow CSS or JavaScript
in a README, but it shows SVG images, and CSS animations inside an SVG still run. Text is turned into paths
(GitHub blocks web fonts inside images), and screenshots are embedded as base64.

```
python3 header.py   # assets/header.svg
python3 parts.py    # everything else: titles, about, stats, Feria, Clavis, work cards, stack, how I work, footer, buttons
```

Needs Python with `fonttools` and `Pillow`.

- **Texts and numbers** live in the scripts (`parts.py`: `about()`, `stats()`, `WORK`, `how()`). Change them there and rebuild.
- **Screenshots:** `assets/projects/<slug>.jpg` (1200 × 800 from vekon.studio/work) for the cards, `assets/screens/` for the header windows.
- **Fonts:** Anton, Inter, JetBrains Mono (`fonts/`, all SIL Open Font License). **Icons:** simple-icons (CC0), lion from `visuals`.
- **Section titles** come in a dark and a light version, switched with `<picture>` in the README. Everything else is a dark card that works on both themes.
- Animations play once when a section scrolls into view, a few loop softly. `prefers-reduced-motion` turns them off.

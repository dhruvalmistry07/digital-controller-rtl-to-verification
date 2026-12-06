"""Generate the SVG graphics used by README.md.

  ../assets/footer.svg               animated footer (squares over waves)
  ../assets/banner.svg               animated header: neon red rain of
                                     falling squares
  assets/truth-table-waveform.svg    timing view of the 16 truth-table rows,
                                     drawn from data/original/practice-data.csv

All text is converted to vector outlines using the Inter typeface, so the
graphics look identical on every device and need no font to be installed
when viewed. Regenerating them needs the Inter OTF files and the fontTools
package (pip install fonttools).

Run from the repository root:  python3 src/make_assets.py
"""
import csv
import math
import random
import sys
from pathlib import Path

try:
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont
except ImportError:
    sys.exit("fontTools is required: pip install fonttools")

ROOT = Path(__file__).resolve().parent.parent          # specification/
REPO_ROOT = ROOT.parent                                 # repository root
PRACTICE = ROOT / "data" / "original" / "practice-data.csv"
FONT_DIR = Path("/usr/share/fonts/opentype/inter")
FONT_FILES = {
    "reg": "Inter-Regular.otf",
    "med": "Inter-Medium.otf",
    "semi": "Inter-SemiBold.otf",
    "title": "InterDisplay-ExtraBold.otf",
}

CYAN, BLUE, VIOLET = "#22D3EE", "#3B82F6", "#A78BFA"
GREEN, AMBER, SLATE, MUTED = "#34D399", "#F59E0B", "#E2E8F0", "#94A3B8"

_fonts = {}


def font(key):
    if key not in _fonts:
        path = FONT_DIR / FONT_FILES[key]
        if not path.exists():
            sys.exit("Font not found: %s" % path)
        f = TTFont(str(path))
        _fonts[key] = (f, f.getGlyphSet(), f.getBestCmap(),
                       f["head"].unitsPerEm, f["hmtx"])
    return _fonts[key]


def text_width(text, key, size, tracking=0.0):
    _, _, cmap, upm, hmtx = font(key)
    scale = size / upm
    total = 0.0
    for ch in text:
        total += hmtx[cmap[ord(ch)]][0] * scale + tracking
    return total - tracking if text else 0.0


def text(txt, x, y, size, key="reg", fill=SLATE, anchor="start",
         tracking=0.0, cls="", opacity=None):
    """Return one SVG path that draws txt as outlines with baseline at y."""
    _, gs, cmap, upm, hmtx = font(key)
    scale = size / upm
    width = text_width(txt, key, size, tracking)
    if anchor == "middle":
        x -= width / 2
    elif anchor == "end":
        x -= width
    pen = SVGPathPen(gs)
    pen_x = 0.0
    for ch in txt:
        name = cmap[ord(ch)]
        gs[name].draw(TransformPen(pen, (1, 0, 0, 1, pen_x, 0)))
        pen_x += hmtx[name][0] + tracking / scale
    attrs = ' class="%s"' % cls if cls else ""
    if opacity is not None:
        attrs += ' opacity="%s"' % opacity
    return ('<path%s fill="%s" transform="translate(%.2f,%.2f) '
            'scale(%.5f,%.5f)" d="%s"/>'
            % (attrs, fill, x, y, scale, -scale, pen.getCommands()))


def square(period, hi, lo, x0, x1):
    d = "M%g,%g" % (x0, lo)
    x = x0
    while x < x1:
        d += " V%g H%g V%g H%g" % (hi, x + period / 2, lo, x + period)
        x += period
    return d


def sine(period, amp, cy, x0, x1, phase=0.0):
    pts, x = [], x0
    while x <= x1:
        y = cy + amp * math.sin(2 * math.pi * (x / period) + phase)
        pts.append("%g,%.2f" % (x, y))
        x += 8
    return "M" + " L".join(pts)


def banner(preview=False, out=None):
    """Neon red banner with a rain of falling squares.

    preview=True freezes the squares at random heights (for a still image).
    """
    W, H = 1280, 440
    rnd = random.Random(7)
    reds = ["#FF1744", "#FF3B4E", "#FF5A5F", "#E11D48", "#FF6B6B", "#FF2D55"]
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" '
         'width="%d" height="%d" role="img" aria-label="Specify Logic by '
         'Dhruval Mistry, Digital VLSI Engineer">' % (W, H, W, H)]
    s.append("""<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#060001"/><stop offset="0.5" stop-color="#14030A"/>
<stop offset="1" stop-color="#220512"/></linearGradient>
<radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">
<stop offset="0" stop-color="#FF1744" stop-opacity="0.2"/>
<stop offset="1" stop-color="#FF1744" stop-opacity="0"/></radialGradient>
<radialGradient id="dim" cx="0.5" cy="0.5" r="0.5">
<stop offset="0" stop-color="#060001" stop-opacity="0.88"/>
<stop offset="0.65" stop-color="#060001" stop-opacity="0.6"/>
<stop offset="1" stop-color="#060001" stop-opacity="0"/></radialGradient>
<linearGradient id="ttl" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#FFFFFF"/><stop offset="0.5" stop-color="#FFB3BA"/>
<stop offset="1" stop-color="#FF2D55"/></linearGradient>
<linearGradient id="rule" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#FF1744" stop-opacity="0"/>
<stop offset="0.5" stop-color="#FF4D5E" stop-opacity="1"/>
<stop offset="1" stop-color="#FF1744" stop-opacity="0"/></linearGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
<path d="M40 0 H0 V40" fill="none" stroke="#7F1D1D" stroke-opacity="0.2"/></pattern>
<filter id="glow" x="-60%" y="-60%" width="220%" height="220%">
<feGaussianBlur stdDeviation="2.6" result="b"/>
<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="tglow" x="-5%" y="-30%" width="110%" height="160%">
<feGaussianBlur stdDeviation="6" result="b"/>
<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>""")
    s.append("""<style>
.sq{animation-name:fall;animation-timing-function:linear;animation-iteration-count:infinite}
@keyframes fall{from{transform:translateY(-60px)}to{transform:translateY(500px)}}
.in1{animation:fin 1s ease-out 0.1s both}
.in2{animation:fin 1s ease-out 0.4s both}
.in3{animation:fin 1s ease-out 0.7s both}
.in4{animation:fin 1s ease-out 1.0s both}
@keyframes fin{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:translateY(0)}}
.led{animation:led 2.4s ease-in-out infinite}
@keyframes led{0%,100%{opacity:1}50%{opacity:0.3}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>""")
    s.append('<rect width="%d" height="%d" fill="url(#bg)"/>' % (W, H))
    s.append('<rect width="%d" height="%d" fill="url(#grid)"/>' % (W, H))
    s.append('<rect width="%d" height="%d" fill="url(#halo)"/>' % (W, H))

    # rain of squares
    count = 78
    for i in range(count):
        size = rnd.choice([6, 8, 10, 12, 14, 18, 22, 26])
        x = 14 + (W - 28) * (i + rnd.random() * 0.9) / count
        col = rnd.choice(reds)
        dur = max(4.5, 15 - size * 0.38 + rnd.uniform(-1.5, 1.5))
        delay = -rnd.uniform(0, dur)
        kind = rnd.random()
        op = rnd.uniform(0.45, 0.95)
        rot = rnd.choice([0, 0, 0, 45, 12, -18])
        if kind < 0.5:
            shape = ('<rect x="%.1f" y="0" width="%d" height="%d" rx="2" '
                     'fill="%s" opacity="%.2f" transform="rotate(%d %.1f %.1f)"/>'
                     % (x, size, size, col, op, rot, x + size / 2, size / 2))
        else:
            shape = ('<rect x="%.1f" y="0" width="%d" height="%d" rx="2" '
                     'fill="none" stroke="%s" stroke-width="1.8" '
                     'opacity="%.2f" transform="rotate(%d %.1f %.1f)"/>'
                     % (x, size, size, col, op, rot, x + size / 2, size / 2))
        if preview:
            y = rnd.uniform(-20, H)
            s.append('<g filter="url(#glow)" transform="translate(0,%.1f)">%s</g>'
                     % (y, shape))
        else:
            s.append('<g class="sq" filter="url(#glow)" style="animation-'
                     'duration:%.1fs;animation-delay:%.1fs">%s</g>'
                     % (dur, delay, shape))

    s.append('<rect x="120" y="86" width="1040" height="290" fill="url(#dim)"/>')
    s.append('<rect x="8" y="8" width="%d" height="%d" rx="14" fill="none" '
             'stroke="#B91C1C" stroke-opacity="0.5"/>' % (W - 16, H - 16))

    cx = W / 2
    s.append('<g class="in2" filter="url(#tglow)">' + text(
        "Digital Controller", cx, 206, 98, "title", "url(#ttl)", "middle",
        tracking=0) + '</g>')
    s.append('<g class="in3"><rect x="%d" y="236" width="220" height="2" '
             'fill="url(#rule)"/><rect class="led" x="%d" y="233" width="8" '
             'height="8" fill="#FF4D5E" filter="url(#glow)" '
             'transform="rotate(45 %d 237)"/></g>' % (cx - 110, cx - 4, cx))
    s.append('<g class="in4">' + text(
        "Logic Specification  \u2192  Verilog RTL  \u2192  Verification",
        cx, 296, 30, "semi", "#FFE3E6", "middle", tracking=0.6) + '</g>')
    s.append('</svg>')
    path = Path(out) if out else REPO_ROOT / "assets" / "banner.svg"
    path.parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text("\n".join(s))


def waveform():
    with PRACTICE.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    signals = [("reset", CYAN), ("enable", BLUE), ("input_a", VIOLET),
               ("input_b", AMBER), ("expected_output", GREEN)]
    step, left, top, rowh = 56, 160, 66, 64
    W = left + step * len(rows) + 30
    H = top + rowh * len(signals) + 40
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" '
         'width="%d" height="%d" role="img" aria-label="Timing view of the '
         '16 truth table rows">' % (W, H, W, H)]
    s.append("""<style>
.cur{animation:cur 10s linear infinite}
@keyframes cur{from{transform:translateX(0)}to{transform:translateX(%dpx)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>""" % (step * len(rows)))
    s.append('<rect width="%d" height="%d" rx="14" fill="#060D20"/>' % (W, H))
    for i, r in enumerate(rows):
        x = left + i * step
        if r["expected_output"] == "1":
            s.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" '
                     'fill-opacity="0.13"/>' % (x, top - 18, step,
                                                rowh * len(signals) + 6, GREEN))
        s.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#1E3A8A" '
                 'stroke-opacity="0.55" stroke-dasharray="3 4"/>'
                 % (x, top - 18, x, top + rowh * len(signals) - 12))
        s.append(text(r["case_id"], x + step / 2, top - 28, 11, "med", MUTED,
                      "middle"))
    for k, (name, color) in enumerate(signals):
        y_hi = top + k * rowh
        y_lo = y_hi + 30
        s.append(text(name, left - 16, y_hi + 24, 13, "med", color, "end"))
        d, prev = "", None
        for i, r in enumerate(rows):
            v = int(r[name])
            x = left + i * step
            y = y_hi if v else y_lo
            if prev is None:
                d += "M%d,%d" % (x, y)
            elif v != prev:
                d += " V%d" % y
            d += " H%d" % (x + step)
            prev = v
        s.append('<path d="%s" fill="none" stroke="%s" stroke-width="2.4"/>'
                 % (d, color))
    s.append('<g class="cur"><line x1="%d" y1="%d" x2="%d" y2="%d" '
             'stroke="#E0F2FE" stroke-opacity="0.8" stroke-width="1.5"/>'
             '</g>' % (left, top - 18, left, top + rowh * len(signals) - 12))
    s.append(text("Only T08 (reset 0, enable 1, input_a 1, input_b 1) drives "
                  "expected_output high", W / 2, H - 14, 12, "med", GREEN,
                  "middle"))
    s.append('</svg>')
    (ROOT / "assets" / "truth-table-waveform.svg").write_text("\n".join(s))


def footer(preview=False, out=None):
    """Animated footer: neon red squares rain over layered red waves."""
    W, H = 1280, 200
    rnd = random.Random(11)
    reds = ["#FF1744", "#FF3B4E", "#FF5A5F", "#E11D48", "#FF6B6B", "#FF2D55"]
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" '
         'width="%d" height="%d" role="img" aria-label="Decorative footer">'
         % (W, H, W, H)]
    s.append("""<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#14030A"/><stop offset="1" stop-color="#060001"/></linearGradient>
<filter id="glow" x="-60%" y="-60%" width="220%" height="220%">
<feGaussianBlur stdDeviation="2.4" result="b"/>
<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>""")
    s.append("""<style>
.sq{animation-name:fall;animation-timing-function:linear;animation-iteration-count:infinite}
@keyframes fall{from{transform:translateY(-40px)}to{transform:translateY(220px)}}
.wv1{animation:wv 11s linear infinite}
.wv2{animation:wv 16s linear infinite reverse}
.wv3{animation:wv 22s linear infinite}
@keyframes wv{from{transform:translateX(0)}to{transform:translateX(-640px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>""")
    s.append('<rect width="%d" height="%d" fill="url(#bg)"/>' % (W, H))
    for i in range(46):
        size = rnd.choice([6, 8, 10, 12, 14, 18])
        x = 12 + (W - 24) * (i + rnd.random() * 0.9) / 46
        col = rnd.choice(reds)
        dur = max(3.5, 11 - size * 0.3 + rnd.uniform(-1, 1))
        delay = -rnd.uniform(0, dur)
        op = rnd.uniform(0.45, 0.95)
        fill = ('fill="%s"' % col if rnd.random() < 0.5 else
                'fill="none" stroke="%s" stroke-width="1.8"' % col)
        shape = ('<rect x="%.1f" y="0" width="%d" height="%d" rx="2" %s '
                 'opacity="%.2f"/>' % (x, size, size, fill, op))
        if preview:
            s.append('<g filter="url(#glow)" transform="translate(0,%.1f)">%s</g>'
                     % (rnd.uniform(-10, 150), shape))
        else:
            s.append('<g class="sq" filter="url(#glow)" style="animation-'
                     'duration:%.1fs;animation-delay:%.1fs">%s</g>'
                     % (dur, delay, shape))

    def wave(period, amp, cy, phase, color, op, cls):
        pts, x = [], -640
        while x <= W + 640:
            y = cy + amp * math.sin(2 * math.pi * (x / period) + phase)
            pts.append("%g,%.2f" % (x, y))
            x += 8
        d = "M" + " L".join(pts) + " L%d,%d L-640,%d Z" % (W + 640, H, H)
        return '<path class="%s" d="%s" fill="%s" fill-opacity="%s"/>' % (
            cls, d, color, op)

    s.append('<g>' + text("Digital Controller", W / 2, 84, 52, "title",
             "#FFFFFF", "middle") + text(
             "Logic Specification  \u2192  Verilog RTL  \u2192  Verification",
             W / 2, 120, 20, "semi", "#FFC2C9", "middle", tracking=0.5)
             + '</g>')
    s.append(wave(640, 14, 150, 0.0, "#6B0A1E", "0.55", "wv3"))
    s.append(wave(640, 12, 162, 1.7, "#B3122F", "0.7", "wv2"))
    s.append(wave(640, 10, 176, 3.4, "#FF1744", "0.85", "wv1"))
    s.append('</svg>')
    path = Path(out) if out else REPO_ROOT / "assets" / "footer.svg"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(s))


def author(preview=False, out=None):
    """Animated footer: neon red squares rain over layered red waves."""
    W, H = 1280, 250
    rnd = random.Random(11)
    reds = ["#FF1744", "#FF3B4E", "#FF5A5F", "#E11D48", "#FF6B6B", "#FF2D55"]
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" '
         'width="%d" height="%d" role="img" aria-label="Author Dhruval Mistry">'
         % (W, H, W, H)]
    s.append("""<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#14030A"/><stop offset="1" stop-color="#060001"/></linearGradient>
<filter id="glow" x="-60%" y="-60%" width="220%" height="220%">
<feGaussianBlur stdDeviation="2.4" result="b"/>
<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="ttl" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#FF8A96"/></linearGradient>
<linearGradient id="w1" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#2A0710"/><stop offset="0.5" stop-color="#7A0F28"/><stop offset="1" stop-color="#2A0710"/></linearGradient>
<linearGradient id="w2" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#5A0B1E"/><stop offset="0.5" stop-color="#B3122F"/><stop offset="1" stop-color="#5A0B1E"/></linearGradient>
<linearGradient id="w3" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#8F0F27"/><stop offset="0.5" stop-color="#FF3B4E"/><stop offset="1" stop-color="#8F0F27"/></linearGradient>
<linearGradient id="bd" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#E11D48"/><stop offset="1" stop-color="#FF4D5E"/></linearGradient>
</defs>""")
    s.append("""<style>
.sq{animation-name:fall;animation-timing-function:linear;animation-iteration-count:infinite}
@keyframes fall{from{transform:translateY(-40px)}to{transform:translateY(220px)}}
.wv1{animation:wv 11s linear infinite}
.wv2{animation:wv 16s linear infinite reverse}
.wv3{animation:wv 22s linear infinite}
@keyframes wv{from{transform:translateX(0)}to{transform:translateX(-640px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>""")
    s.append('<rect width="%d" height="%d" fill="url(#bg)"/>' % (W, H))
    for i in range(46):
        size = rnd.choice([6, 8, 10, 12, 14, 18])
        x = 12 + (W - 24) * (i + rnd.random() * 0.9) / 46
        col = rnd.choice(reds)
        dur = max(3.5, 11 - size * 0.3 + rnd.uniform(-1, 1))
        delay = -rnd.uniform(0, dur)
        op = rnd.uniform(0.45, 0.95)
        fill = ('fill="%s"' % col if rnd.random() < 0.5 else
                'fill="none" stroke="%s" stroke-width="1.8"' % col)
        shape = ('<rect x="%.1f" y="0" width="%d" height="%d" rx="2" %s '
                 'opacity="%.2f"/>' % (x, size, size, fill, op))
        if preview:
            s.append('<g filter="url(#glow)" transform="translate(0,%.1f)">%s</g>'
                     % (rnd.uniform(-10, 150), shape))
        else:
            s.append('<g class="sq" filter="url(#glow)" style="animation-'
                     'duration:%.1fs;animation-delay:%.1fs">%s</g>'
                     % (dur, delay, shape))

    def wave(period, amp, cy, phase, color, op, cls):
        pts, x = [], -640
        while x <= W + 640:
            y = cy + amp * math.sin(2 * math.pi * (x / period) + phase)
            pts.append("%g,%.2f" % (x, y))
            x += 8
        d = "M" + " L".join(pts) + " L%d,%d L-640,%d Z" % (W + 640, H, H)
        return '<path class="%s" d="%s" fill="%s" fill-opacity="%s"/>' % (
            cls, d, color, op)

    GH = ("M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113"
          ".82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042"
          "-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 "
          "1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998."
          "108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31."
          "465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 "
          "1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 "
          "3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 "
          "1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 "
          "1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 "
          "17.592 24 12.297c0-6.627-5.373-12-12-12")
    lab, val = "GITHUB", "DHRUVALMISTRY07"
    th = 44; y0 = 116; pad = 22; icon = 22; gap = 12
    lw = pad + icon + gap + text_width(lab, "semi", 16, 3) + pad
    vw = pad + text_width(val, "semi", 16, 3) + pad
    x0 = W / 2 - (lw + vw) / 2
    s.append(text("Dhruval Mistry", W / 2, 84, 52, "title", "url(#ttl)", "middle"))
    s.append('<g><rect x="%.1f" y="%d" width="%.1f" height="%d" fill="#0B1020" stroke="#FF4D5E" stroke-opacity="0.45"/>'
             '<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="url(#bd)"/>'
             '<path fill="#FFFFFF" transform="translate(%.1f,%.1f) scale(%.4f)" d="%s"/>'
             % (x0, y0, lw, th, x0 + lw, y0, vw, th,
                x0 + pad, y0 + (th - icon) / 2, icon / 24.0, GH)
             + text(lab, x0 + pad + icon + gap, y0 + 28, 16, "semi", "#FFFFFF",
                    tracking=3)
             + text(val, x0 + lw + pad, y0 + 28, 16, "semi", "#FFFFFF",
                    tracking=3) + '</g>')
    s.append(wave(640, 14, 198, 0.0, "url(#w1)", "0.95", "wv3"))
    s.append(wave(640, 12, 210, 1.7, "url(#w2)", "0.9", "wv2"))
    s.append(wave(640, 10, 224, 3.4, "url(#w3)", "1", "wv1"))
    s.append('</svg>')
    path = Path(out) if out else REPO_ROOT / "assets" / "author.svg"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(s))




def banner2(preview=False, out=None):
    """Animated footer: neon red squares rain over layered red waves."""
    W, H = 1280, 320
    rnd = random.Random(11)
    reds = ["#FF1744", "#FF3B4E", "#FF5A5F", "#E11D48", "#FF6B6B", "#FF2D55"]
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" '
         'width="%d" height="%d" role="img" aria-label="Digital Controller">'
         % (W, H, W, H)]
    s.append("""<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#14030A"/><stop offset="1" stop-color="#060001"/></linearGradient>
<filter id="glow" x="-60%" y="-60%" width="220%" height="220%">
<feGaussianBlur stdDeviation="2.4" result="b"/>
<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="ttl" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#FF8A96"/></linearGradient>
<linearGradient id="w1" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#2A0710"/><stop offset="0.5" stop-color="#7A0F28"/><stop offset="1" stop-color="#2A0710"/></linearGradient>
<linearGradient id="w2" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#5A0B1E"/><stop offset="0.5" stop-color="#B3122F"/><stop offset="1" stop-color="#5A0B1E"/></linearGradient>
<linearGradient id="w3" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#8F0F27"/><stop offset="0.5" stop-color="#FF3B4E"/><stop offset="1" stop-color="#8F0F27"/></linearGradient>
<linearGradient id="bd" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#E11D48"/><stop offset="1" stop-color="#FF4D5E"/></linearGradient>
</defs>""")
    s.append("""<style>
.sq{animation-name:fall;animation-timing-function:linear;animation-iteration-count:infinite}
@keyframes fall{from{transform:translateY(-40px)}to{transform:translateY(220px)}}
.wv1{animation:wv 11s linear infinite}
.wv2{animation:wv 16s linear infinite reverse}
.wv3{animation:wv 22s linear infinite}
@keyframes wv{from{transform:translateX(0)}to{transform:translateX(-640px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>""")
    s.append('<rect width="%d" height="%d" fill="url(#bg)"/>' % (W, H))
    for i in range(46):
        size = rnd.choice([6, 8, 10, 12, 14, 18])
        x = 12 + (W - 24) * (i + rnd.random() * 0.9) / 46
        col = rnd.choice(reds)
        dur = max(3.5, 11 - size * 0.3 + rnd.uniform(-1, 1))
        delay = -rnd.uniform(0, dur)
        op = rnd.uniform(0.45, 0.95)
        fill = ('fill="%s"' % col if rnd.random() < 0.5 else
                'fill="none" stroke="%s" stroke-width="1.8"' % col)
        shape = ('<rect x="%.1f" y="0" width="%d" height="%d" rx="2" %s '
                 'opacity="%.2f"/>' % (x, size, size, fill, op))
        if preview:
            s.append('<g filter="url(#glow)" transform="translate(0,%.1f)">%s</g>'
                     % (rnd.uniform(-10, 150), shape))
        else:
            s.append('<g class="sq" filter="url(#glow)" style="animation-'
                     'duration:%.1fs;animation-delay:%.1fs">%s</g>'
                     % (dur, delay, shape))

    def wave(period, amp, cy, phase, color, op, cls):
        pts, x = [], -640
        while x <= W + 640:
            y = cy + amp * math.sin(2 * math.pi * (x / period) + phase)
            pts.append("%g,%.2f" % (x, y))
            x += 8
        d = "M" + " L".join(pts) + " L%d,%d L-640,%d Z" % (W + 640, H, H)
        return '<path class="%s" d="%s" fill="%s" fill-opacity="%s"/>' % (
            cls, d, color, op)

    s.append(text("Digital Controller", W / 2, 128, 88, "title", "url(#ttl)",
                  "middle", tracking=0.5))
    s.append(text("Logic Specification  \u2192  Verilog RTL  \u2192  Verification",
                  W / 2, 196, 34, "semi", "#FFFFFF", "middle", tracking=1.2))
    s.append(wave(640, 14, 268, 0.0, "url(#w1)", "0.95", "wv3"))
    s.append(wave(640, 12, 280, 1.7, "url(#w2)", "0.9", "wv2"))
    s.append(wave(640, 10, 294, 3.4, "url(#w3)", "1", "wv1"))
    s.append('</svg>')
    path = Path(out) if out else REPO_ROOT / "assets" / "author.svg"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(s))






if __name__ == "__main__":
    banner2(out=REPO_ROOT / "assets" / "banner.svg")
    author(out=REPO_ROOT / "assets" / "footer.svg")
    waveform()
    print("written: ../assets/banner.svg")
    print("written: ../assets/footer.svg")
    print("written: assets/truth-table-waveform.svg")

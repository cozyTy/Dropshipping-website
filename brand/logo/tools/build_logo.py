"""Build the Maison Mellow 'Sleeping Moon' logo masters (pure geometry + outlined type)."""
import math, sys, pathlib
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SERIF, SANS = sys.argv[2], sys.argv[3]
PLUM, CREAM, GOLD = "#4A2C40", "#F3ECE1", "#B8925A"

def f(v): return f"{v:.2f}".rstrip("0").rstrip(".")

def eye_path(cx, cy, R, w, lash_w, lash_len, lash_angles, end_deg):
    """Closed eyelid (arc of circle centred above) with lashes, as ONE clean contour."""
    ri, ro = R - w / 2, R + w / 2
    P = lambda r, t: (cx + r * math.sin(math.radians(t)), cy + r * math.cos(math.radians(t)))
    def side(t, s, d):  # point at distance d along lash axis t, offset s perpendicular
        u = (math.sin(math.radians(t)), math.cos(math.radians(t)))
        n = (math.cos(math.radians(t)), -math.sin(math.radians(t)))
        return (cx + d * u[0] + s * n[0], cy + d * u[1] + s * n[1])
    a = end_deg
    d = []
    x, y = P(ri, -a); d.append(f"M{f(x)} {f(y)}")
    x, y = P(ri, a); d.append(f"A{f(ri)} {f(ri)} 0 0 0 {f(x)} {f(y)}")
    x, y = P(ro, a); d.append(f"A{f(w/2)} {f(w/2)} 0 0 1 {f(x)} {f(y)}")  # right cap
    hw = lash_w / 2
    for t in sorted(lash_angles, reverse=True):
        dd = math.sqrt(ro ** 2 - hw ** 2)
        x, y = side(t, hw, dd); d.append(f"A{f(ro)} {f(ro)} 0 0 1 {f(x)} {f(y)}")
        x, y = side(t, hw, ro + lash_len); d.append(f"L{f(x)} {f(y)}")
        x, y = side(t, -hw, ro + lash_len); d.append(f"A{f(hw)} {f(hw)} 0 0 1 {f(x)} {f(y)}")
        x, y = side(t, -hw, dd); d.append(f"L{f(x)} {f(y)}")
    x, y = P(ro, -a); d.append(f"A{f(ro)} {f(ro)} 0 0 1 {f(x)} {f(y)}")
    x, y = P(ri, -a); d.append(f"A{f(w/2)} {f(w/2)} 0 0 1 {f(x)} {f(y)}Z")  # left cap
    return "".join(d)

def circle(cx, cy, r):
    return f"M{f(cx-r)} {f(cy)}A{f(r)} {f(r)} 0 1 1 {f(cx+r)} {f(cy)}A{f(r)} {f(r)} 0 1 1 {f(cx-r)} {f(cy)}Z"

def moon(small=False):
    # Eye sits a touch below centre (reads as a resting face), overshoot-free circle r=108.
    if small:
        eye = eye_path(128, 58, 84, 24, 22, 20, [-30, 0, 30], 46)
    else:
        eye = eye_path(128, 62, 82, 17, 15, 25, [-30, 0, 30], 46)
    return circle(128, 128, 108) + eye

def text_path(text, font_file, size, tracking=0.0, wght=None):
    blob = hb.Blob.from_file_path(font_file); face = hb.Face(blob); font = hb.Font(face)
    if wght: font.set_variations({"wght": wght})
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    tt = TTFont(font_file); gs = tt.getGlyphSet(location={"wght": wght} if wght else None)
    upem = tt["head"].unitsPerEm; k = size / upem
    order = tt.getGlyphOrder(); pen = SVGPathPen(gs); x = 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        g = order[info.codepoint]
        tp = TransformPen(pen, (k, 0, 0, -k, (x + pos.x_offset) * k, 0))
        gs[g].draw(tp)
        x += pos.x_advance + tracking * upem
    width = (x - tracking * upem) * k
    return pen.getCommands(), width

def svg(vb, body, title="Maison Mellow logo"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"><title>{title}</title>{body}</svg>\n'

def write(name, content): (OUT / name).write_text(content); print("wrote", name)

m, ms = moon(), moon(True)
for tag, col in [("", "#000"), ("-plum", PLUM), ("-cream", CREAM)]:
    write(f"symbol{tag}.svg", svg("0 0 256 256", f'<path fill-rule="evenodd" fill="{col}" d="{m}"/>'))
write("symbol-small.svg", svg("0 0 256 256", f'<path fill-rule="evenodd" fill="#000" d="{ms}"/>'))

# Wordmark: Cormorant Garamond Medium, slightly tracked; descriptor in Jost.
word, ww = text_path("Maison Mellow", SERIF, 120, tracking=0.03, wght=500)
tag, tw = text_path("SLEEP, SOFTLY", SANS, 26, tracking=0.32, wght=450)
cap = 120 * 0.63  # approx cap height of Cormorant
def lockups(col, suffix):
    # Horizontal: symbol 256 tall, wordmark baseline aligned to optical centre of moon.
    gap = 56; x0 = 256 + gap; base = 128 + cap / 2 - 4
    W = x0 + ww + 8
    body = (f'<path fill-rule="evenodd" fill="{col}" d="{m}"/>'
            f'<path fill="{col}" transform="translate({f(x0)} {f(base)})" d="{word}"/>')
    write(f"horizontal{suffix}.svg", svg(f"0 20 {f(W)} 216", body))
    # Horizontal with tagline
    body2 = (f'<path fill-rule="evenodd" fill="{col}" d="{m}"/>'
             f'<path fill="{col}" transform="translate({f(x0)} {f(base-14)})" d="{word}"/>'
             f'<path fill="{col}" transform="translate({f(x0+4)} {f(base+38)})" d="{tag}"/>')
    write(f"horizontal-tagline{suffix}.svg", svg(f"0 20 {f(W)} 216", body2))
    # Stacked
    SW = max(ww, 256) + 40; sx = (SW - 256) / 2; tx = (SW - ww) / 2
    body3 = (f'<g transform="translate({f(sx)} 0)"><path fill-rule="evenodd" fill="{col}" d="{m}"/></g>'
             f'<path fill="{col}" transform="translate({f(tx)} {f(256+40+cap)})" d="{word}"/>')
    write(f"stacked{suffix}.svg", svg(f"0 10 {f(SW)} {f(256+40+cap+46)}", body3))
    # Wordmark only
    write(f"wordmark{suffix}.svg", svg(f"-4 {f(-cap-8)} {f(ww+8)} {f(cap+40)}",
          f'<path fill="{col}" d="{word}"/>'))
for col, suf in [("#000", ""), (PLUM, "-plum"), (CREAM, "-cream")]:
    lockups(col, suf)

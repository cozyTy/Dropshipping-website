"""Print files for CJ: thank-you insert card (85x55 mm) and round pouch sticker (40 mm), 3 mm bleed."""
import sys, pathlib
src = pathlib.Path(__file__).with_name("build_logo.py").read_text().split("m, ms = moon()")[0]
OUTDIR, SERIF_F, SANS_F = sys.argv[1], sys.argv[2], sys.argv[3]
sys.argv = [sys.argv[0], OUTDIR, SERIF_F, SANS_F]; exec(src)
B = 3  # bleed mm
def doc(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w+2*B}mm" height="{h+2*B}mm" '
            f'viewBox="{-B} {-B} {w+2*B} {h+2*B}"><title>{title}</title>{body}</svg>\n')
def txt(s, font, size_mm, x, y, col, track=0.0, anchor="middle"):
    p, wd = text_path(s, font, 100, tracking=track); k = size_mm / 100
    dx = {"middle": -wd / 2, "start": 0}[anchor]
    return f'<path fill="{col}" transform="translate({f(x)} {f(y)}) scale({k}) translate({f(dx)} 0)" d="{p}"/>'
def mark(cx, cy, d, col):
    k = d / 216  # circle r=108 -> diameter 216 units
    return f'<path fill-rule="evenodd" fill="{col}" transform="translate({f(cx)} {f(cy)}) scale({k:.5f}) translate(-128 -128)" d="{moon()}"/>'
W, H = 85, 55
front = (f'<rect x="{-B}" y="{-B}" width="{W+2*B}" height="{H+2*B}" fill="{PLUM}"/>' + mark(W/2, 21, 20, CREAM)
         + txt("Maison Mellow", SERIF, 8.2, W/2, 41, CREAM, 0.03))
back = (f'<rect x="{-B}" y="{-B}" width="{W+2*B}" height="{H+2*B}" fill="{CREAM}"/>'
        + txt("Thank you", SERIF, 7.5, W/2, 17, PLUM, 0.02)
        + txt("DANK JE  ·  MERCI  ·  DANKE", SANS, 2.4, W/2, 24.5, GOLD, 0.25)
        + txt("Sleep, softly.", SERIF, 4.6, W/2, 34, PLUM, 0.02)
        + txt("maisonmellow.co", SANS, 2.6, W/2, 46, PLUM, 0.18))
write("insert-card-front.svg", doc(W, H, front, "Maison Mellow insert card front"))
write("insert-card-back.svg", doc(W, H, back, "Maison Mellow insert card back"))
D = 40
stk = (f'<circle cx="{D/2}" cy="{D/2}" r="{D/2+B}" fill="{PLUM}"/>' + mark(D/2, 16.5, 17, CREAM)
       + txt("MAISON MELLOW", SANS, 2.6, D/2, 31.5, CREAM, 0.3))
write("pouch-sticker-40mm.svg", doc(D, D, stk, "Maison Mellow pouch sticker"))

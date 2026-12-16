# Maison Mellow – logo kit ("Sleeping Moon")

A full moon that has closed its eye: night, rest and lashes in one calm shape.

## Files
| Folder | What | Use it for |
|---|---|---|
| `final/` | Master SVGs: `symbol`, `horizontal`, `horizontal-tagline`, `stacked`, `wordmark` – each in black, `-navy`, `-cream` | Everything (scalable, all text already outlined) |
| `final/symbol-small.svg` | Thicker-line version | Sizes under 24 px only |
| `exports/symbol/` | `favicon.ico`, `favicon.svg`, app icons, `site.webmanifest`, `head-snippet.html` | Shopify favicon / phone icons |
| `exports/<lockup>/` | Black, white, navy SVG + 1200 px PNG | Website header, socials, documents |
| `exports/png-color/` | Colour PNGs (1200 px) | Quick use (Canva, Instagram) |
| `print/` | Insert card 85×55 mm (front/back) and round pouch sticker Ø40 mm, with 3 mm bleed; SVG + 300 dpi PNG | Send to CJ with the packaging quote |
| `board/` | Presentation with mockups | Overview |

## Colours
| Name | HEX | RGB | CMYK (approx.) | Use |
|---|---|---|---|---|
| Midnight | `#1E2A47` | 30 42 71 | 85 70 35 45 | Logo, text, dark backgrounds |
| Moon-milk | `#F3ECE1` | 243 236 225 | 3 5 10 0 | Light backgrounds, logo on navy |
| Soft gold | `#B8925A` | 184 146 90 | 25 40 70 10 | Small accents only (never the logo) |

CMYK values are approximate – ask the printer for a proof or their nearest Pantone match.

## Type
- Name: **Cormorant Garamond Medium** (SIL Open Font License – free, logo use allowed).
- Supporting text / tagline: **Jost** (SIL Open Font License).

## Rules
- **Clear space:** keep empty space around the logo of at least ½ the moon's diameter.
- **Minimum size:** symbol 16 px on screen (use `symbol-small` below 24 px) / 6 mm in print; horizontal lockup 120 px wide / 30 mm in print.
- **Backgrounds:** navy logo on cream or white; cream logo on navy; black or white only when one colour is required.
- **Don't:** stretch, rotate, add shadows or gradients, change colours, recolour the eye separately, put it on busy photos, or rewrite the name in another font.

## Before heavy spending
Do a trademark check of the name and logo (Benelux: boip.int, EU: euipo.europa.eu / tmdn.org TMview). This kit is not legal clearance.

## Rebuilding
`tools/build_logo.py` and `tools/build_print.py` regenerate all masters from pure geometry and the two fonts (pass the font files as arguments).

"""Study 03: Crop-disease diagnosis from photos, drone video and satellite data, Morocco. Reported elements only.
Sources: Challenge.ma (MAP), "IA: la startup marocaine DeepLeaf remporte le Prix de l'innovation de la FAO" (3 Dec 2026);
Atalayar, "Moroccan company Deep Leaf offers advanced technological solutions for the agricultural sector";
We Are Tech Africa, "Aboulmanadel El Mahdi uses AI to improve crop surveillance" (23 Sep 2025)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from wiredraw import Sheet, GREY, INK

s = Sheet(scale=5.4, origin=(270, 262))
P = s.p
LX, LZ = 56.0, 44.0               # field drawn to no reported size: no dimensions given

# ---- the field (crop not named in the reporting): outline and planting rows only
s.wpoly([(0, 0, 0), (LX, 0, 0), (LX, 0, LZ), (0, 0, LZ)], w=1.3)
for x in [2.0 + 4 * i for i in range(14)]:
    s.wline((x, 0, 1.0), (x, 0, LZ - 1.0), w=0.45, col=GREY)
    for z in [3.0 + 5 * k for k in range(9)]:          # plants as small marks along each row
        a = P(x, 0, z)
        s.line((a[0], a[1]), (a[0], a[1] - 4), 0.6, GREY)
s.keynote(4, (P(LX, 0, LZ)[0] + 26, P(LX, 0, LZ)[1] + 4), P(LX - 3, 0, LZ - 2))

# ---- 1 affected plant, photographed by the farmer -> detail A
fx, fz = 26.0, LZ - 1.0
pa = P(fx, 0, fz)
for dx, h in ((-5, 16), (0, 22), (5, 15)):
    s.line(pa, (pa[0] + dx, pa[1] - h), 0.9)
s.circle((pa[0] - 6, pa[1] - 13), 3, 0.8); s.circle((pa[0] + 6, pa[1] - 16), 3, 0.8)
s.marker("A", (pa[0] - 34, pa[1] + 30))
s.line((pa[0] - 26, pa[1] + 23), (pa[0] - 2, pa[1] + 2), 0.6)
s.keynote(1, (pa[0] + 30, pa[1] + 30), (pa[0] + 2, pa[1] + 2))

# ---- 2 drone filming the field for video analysis
dx, dy, dz = 38.0, 20.0, 12.0
c = P(dx, dy, dz)
s.rect(c[0] - 6, c[1] - 3, 12, 6, 1.0)
for ox in (-14, 14):
    s.line((c[0] + ox * 0.45, c[1]), (c[0] + ox, c[1] - 2), 0.9)
    s.out.append(f'<ellipse cx="{c[0] + ox:.1f}" cy="{c[1] - 3:.1f}" rx="7" ry="1.8" fill="none" stroke="#1c1c1b" stroke-width="0.8"/>')
foot = [(dx - 7, 0, dz - 5), (dx + 7, 0, dz - 5), (dx + 7, 0, dz + 5), (dx - 7, 0, dz + 5)]
s.wpoly(foot, w=0.6, col=GREY, dash="3 3")
for q in foot:
    s.line((c[0], c[1] + 3), P(*q), 0.5, GREY, "1.5 4")
s.keynote(2, (c[0] + 36, c[1] - 18))

# ---- 3 satellite monitoring
sat = (96, 70)
s.rect(sat[0] - 9, sat[1] - 7, 18, 14, 1.0)
s.rect(sat[0] - 34, sat[1] - 5, 20, 10, 0.8); s.rect(sat[0] + 14, sat[1] - 5, 20, 10, 0.8)
for tgt in (P(0, 0, 0), P(0, 0, LZ)):
    s.line((sat[0], sat[1] + 9), tgt, 0.5, GREY, "2 5")
s.keynote(3, (sat[0] + 52, sat[1] - 8))

# ---- DETAIL A: the farmer's phone - photo in, diagnosis and advice back
s.detail_frame(520, 34, 242, 330, "A", "Photo in, advice back")
px, py, pw, ph = 596, 72, 112, 270
s.rect(px, py, pw, ph, 1.2, rx=14)
s.rect(px + 8, py + 20, pw - 16, ph - 44, 0.8, rx=3)
# sent photo of the affected leaf (right-aligned, outgoing)
bx, by = px + 40, py + 30
s.rect(bx, by, 56, 50, 0.8, rx=3)
lf = [(bx + 10, by + 40), (bx + 22, by + 14), (bx + 44, by + 8), (bx + 40, by + 30)]
s.pline(lf + [lf[0]], 0.9)
s.line((bx + 10, by + 40), (bx + 40, by + 16), 0.6)
for sp in ((bx + 28, by + 22), (bx + 34, by + 28), (bx + 24, by + 30)):
    s.circle(sp, 2.0, 0.7)
s.text(bx + 54, by + 60, "photo", 8, GREY, "end")
# reply bubbles (incoming): text, image, voice
s.rect(px + 14, py + 104, 66, 34, 0.8, rx=4)
s.text(px + 20, py + 118, "possible", 8, INK); s.text(px + 20, py + 130, "disease", 8, INK)
s.rect(px + 14, py + 146, 66, 34, 0.8, rx=4)
s.text(px + 20, py + 160, "how to", 8, INK); s.text(px + 20, py + 172, "treat it", 8, INK)
s.rect(px + 14, py + 188, 66, 18, 0.8, rx=9)
s.circle((px + 24, py + 197), 3.5, 0.8)
s.pline([(px + 32, py + 197), (px + 36, py + 192), (px + 40, py + 202), (px + 44, py + 193),
         (px + 48, py + 200), (px + 52, py + 195), (px + 56, py + 199), (px + 60, py + 196), (px + 70, py + 197)], 0.7)
s.text(px + 14, py + 220, "text, image, voice", 7.6, GREY)
s.keynote(5, (px - 38, py + 60), (px, py + 60))
s.keynote(6, (px - 38, py + 160), (px, py + 160))

# ---- legend, notes, flow, title
end = s.legend([
    (1, "Affected plant", ["The farmer photographs a sick plant,", "leaf or fruit. Crops not named."]),
    (2, "Drone", ["Films the field; video analysis detects", "disease. Drone type not reported."]),
    (3, "Satellite monitoring", ["Satellite data combined with weather", "and soil data for local conditions."]),
    (4, "Field", ["Size, crop and location not reported."]),
    (5, "Phone app or WhatsApp chatbot", ["The photo is sent from a smartphone app", "or a multilingual WhatsApp chatbot."]),
    (6, "Diagnosis and advice", ["Possible diseases and how to treat them,", "by text, image or voice, in own language."]),
], y=48)
s.notes("Company claims, earlier profiles (they differ)", [
    "Diagnoses 700+ problems on 38+ crops (Atalayar)",
    "or 1,000+ on 80+ crops (We Are Tech Africa)",
    "96% accuracy claimed (Atalayar)",
    "Founded 2023; FAO Innovation Award 2026, Rome",
], y=end + 10)

s.flow([
    ["Farmer's photo", "of a sick plant,", "leaf or fruit"],
    ["Drone video", "of the field"],
    ["Satellite, weather", "and soil data"],
    ["DeepLeaf AI models", "detect disease,", "pests, deficiencies"],
    ["Phone app or", "WhatsApp chatbot"],
    ["Farmer", "diagnosis and treatment", "in own language"],
], y=612, x1=1170)

s.title_block(3, "Crop-disease diagnosis from a photo",
              "Morocco (no farm or region named) · DeepLeaf, founder and CEO El Mehdi Aboulmanadel",
              ["Sources: Challenge.ma / MAP, FAO Innovation Award 2026;",
               "Atalayar; We Are Tech Africa"], date="December 2026")

out = os.path.join(os.path.dirname(__file__), "..", "03-morocco-deepleaf.svg")
print(s.save(out))

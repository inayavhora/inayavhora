"""Study 04: Farm sensors and an AI spraying drone near Bengaluru. Reported elements only.
Sources: CNA, "Indian startups turn to AI to help farmers tackle unpredictable weather" (Priyata Brajabasi, 11 Dec 2026);
Techeblog, "Suind Bumblebee drone tree spraying" (28 Oct 2024).
The reporting does not describe what the DigiCrop devices look like or where they stand on the farm, and gives no farm size,
so the devices are drawn as dashed placeholders and nothing is dimensioned. Plot arrangement is schematic."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from wiredraw import Sheet, GREY, INK

s = Sheet(scale=5.0, origin=(275, 285))
P = s.p

# ---- paddy (no size reported): plot outline, bunded rows of seedlings
PX0, PX1, PZ0, PZ1 = 0.0, 34.0, 0.0, 44.0
s.wpoly([(PX0, 0, PZ0), (PX1, 0, PZ0), (PX1, 0, PZ1), (PX0, 0, PZ1)], w=1.3)
for x in [2.0 + 2.5 * i for i in range(13)]:
    for z in [2.0 + 2.5 * k for k in range(17)]:
        a = P(x, 0, z)
        s.line((a[0] - 1.2, a[1]), (a[0] - 1.8, a[1] - 3.2), 0.45, GREY)
        s.line((a[0] + 1.2, a[1]), (a[0] + 1.8, a[1] - 3.2), 0.45, GREY)
s.keynote(1, (P(PX0, 0, PZ1)[0] - 30, P(PX0, 0, PZ1)[1] + 4), P(PX0 + 2, 0, PZ1 - 2))

# ---- millet (no size reported): plot outline, upright stalks with heads
MX0, MX1, MZ0, MZ1 = 38.0, 60.0, 0.0, 22.0
s.wpoly([(MX0, 0, MZ0), (MX1, 0, MZ0), (MX1, 0, MZ1), (MX0, 0, MZ1)], w=1.3)
for x in [40.0 + 3 * i for i in range(7)]:
    for z in [2.0 + 3 * k for k in range(7)]:
        a = P(x, 0, z)
        s.line(a, (a[0], a[1] - 8), 0.5, GREY)
        s.line((a[0], a[1] - 8), (a[0], a[1] - 11), 1.3, GREY)
s.keynote(2, (P(MX1, 0, MZ0)[0] + 26, P(MX1, 0, MZ0)[1] - 6), P(MX1 - 2, 0, MZ0 + 2))

# ---- polyhouse (no size reported): hoop frame, vegetables and flowers inside
HX0, HX1, HZ0, HZ1, HH = 40.0, 58.0, 28.0, 40.0, 4.0
arcs = []
for x in [HX0 + i * (HX1 - HX0) / 6 for i in range(7)]:
    pts = [P(x, HH * math.sin(math.pi * t / 12), HZ0 + (HZ1 - HZ0) * t / 12) for t in range(13)]
    arcs.append(pts)
# plants inside first (behind the cover lines)
for x in [42.0 + 2.6 * i for i in range(6)]:
    for z in (31.0, 34.0, 37.0):
        a = P(x, 0, z)
        s.line(a, (a[0], a[1] - 5), 0.5, GREY)
        s.circle((a[0], a[1] - 6.5), 1.6, 0.5, GREY)
for pts in arcs:
    s.pline(pts, 0.9)
for k in (0, 3, 6, 9, 12):
    s.pline([arcs[0][k], arcs[-1][k]], 0.6)
s.pline([P(HX0, 0, HZ0), P(HX1, 0, HZ0)], 0.9)
s.pline([P(HX0, 0, HZ1), P(HX1, 0, HZ1)], 0.9)
s.keynote(3, (P(HX1, 0, HZ1)[0] + 28, P(HX1, 0, HZ1)[1] + 18), P(HX1 - 1, 0, HZ1 - 1))

# ---- DigiCrop C-eye and Alpha devices: form and position not reported -> dashed placeholders
for (x, z) in ((17.0, 22.0), (49.0, 2.5)):
    a = P(x, 0, z)
    s.out.append(f'<rect x="{a[0]-6:.1f}" y="{a[1]-12:.1f}" width="12" height="12" fill="#ffffff" stroke="{INK}" stroke-width="1" stroke-dasharray="2 2"/>')
    s.text(a[0], a[1] - 3, "?", 8, GREY, "middle")
d1, d2 = P(17.0, 0, 22.0), P(49.0, 0, 2.5)
s.keynote(4, (d1[0] - 40, d1[1] - 30), (d1[0] - 6, d1[1] - 8))
s.keynote(4, (d2[0] + 4, d2[1] - 44), (d2[0], d2[1] - 12))

# ---- satellite imagery
sat = (86, 70)
s.rect(sat[0] - 9, sat[1] - 7, 18, 14, 1.0)
s.rect(sat[0] - 34, sat[1] - 5, 20, 10, 0.8); s.rect(sat[0] + 14, sat[1] - 5, 20, 10, 0.8)
for tgt in (P(0, 0, 0), P(0, 0, PZ1)):
    s.line((sat[0], sat[1] + 9), tgt, 0.5, GREY, "2 5")
s.keynote(5, (sat[0] + 52, sat[1] - 8))

# ---- DETAIL A: Suind Bumblebee spraying drone (separate company; no site named)
s.detail_frame(520, 34, 242, 300, "A", "Suind Bumblebee (site not named)")
cx, cy = 641, 140
s.rect(cx - 22, cy - 8, 44, 16, 1.1, rx=3)                       # body
for ox in (-1, 1):
    for oy in (-1, 1):
        ax, ay = cx + ox * 50, cy + oy * 10 - 10
        s.line((cx + ox * 20, cy + oy * 4), (ax, ay + 6), 1.0)        # arms
        s.out.append(f'<ellipse cx="{ax:.1f}" cy="{ay:.1f}" rx="20" ry="4" fill="none" stroke="{INK}" stroke-width="0.8"/>')
        s.line((ax, ay), (ax, ay + 6), 1.0)
s.circle((cx, cy + 14), 5, 1.0)                                  # camera
s.circle((cx, cy + 14), 2, 0.7)
s.keynote(6, (cx - 92, cy + 38), (cx - 4, cy + 16))
# spray falling evenly onto tree canopies (rubber trees named by Techeblog)
for i in range(-6, 7):
    s.line((cx + i * 3, cy + 22), (cx + i * 9, cy + 92), 0.4, GREY, "1 4")
for tx in (cx - 62, cx, cx + 62):
    s.line((tx, 316), (tx, 268), 1.0)
    s.out.append(f'<ellipse cx="{tx:.1f}" cy="254" rx="26" ry="18" fill="#ffffff" stroke="{INK}" stroke-width="0.9"/>')
s.line((540, 316), (742, 316), 0.6, GREY)
s.keynote(7, (cx + 98, 236), (cx + 88, 250))

# ---- legend, notes, flow, title
end = s.legend([
    (1, "Paddy", ["Grown by Chekkaputtaiah, 53, on a farm", "about 150 km outside Bengaluru."]),
    (2, "Millet", ["On the same farm. Plot sizes not reported."]),
    (3, "Polyhouse", ["Vegetables and flowers grown under cover."]),
    (4, "DigiCrop C-eye and Alpha devices", ["Measure up to 13 parameters, e.g. soil", "moisture, humidity. Form, number, place unreported."]),
    (5, "Satellite imagery", ["Combined with the device readings", "and weather forecasts."]),
    (6, "Bumblebee drone", ["Suind's spraying drone: cameras and AI", "to navigate fields and detect obstacles."]),
    (7, "Even spraying of leaves", ["Nano-particle spraying (Techeblog, which", "shows rubber trees). Partners spray per acre."]),
], y=48)
s.notes("Reported", [
    "DigiCrop install US$80-380, then from US$3/month",
    "Monsoon rain nearly 13% below average (IMD)",
    "Karnataka AgriTech Mission pilot since Sept: Mandya,",
    "Belagavi, Vijayapura, Hassan, Shivamogga",
], y=end + 8)

s.flow([
    ["C-eye and Alpha", "up to 13 readings", "on the farm"],
    ["Satellite imagery", "and weather", "forecasts"],
    ["DigiCrop AI", "analysis"],
    ["Advice", "irrigate or not; fertiliser:", "which, how much, when;", "pesticides needed?"],
    ["Farmer", "how the advice reaches", "him is not reported"],
], y=612, x1=1170, h=64)

s.title_block(4, "Farm sensors and a spraying drone",
              "A farm about 150 km outside Bengaluru, India · DigiCrop Agriculture Solutions; Suind Autonomous Systems",
              ["Sources: CNA, “Indian startups turn to AI to help farmers”;",
               "Techeblog, Suind Bumblebee"], date="December 2026")

out = os.path.join(os.path.dirname(__file__), "..", "04-bengaluru-farm-sensors.svg")
print(s.save(out))

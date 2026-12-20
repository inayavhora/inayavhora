"""Study 05: Offline pepper-leaf disease check, Nsukka Yellow Pepper, Enugu State. Reported elements only.
Sources: ATPS, "From soil to scale: How AI helped a Nigerian farmer reclaim her harvest and her voice" (2026);
ATPS Technopolicy Brief No. 86, "Leveraging Artificial Intelligence for Sustainable Production and Market Access
to Nsukka Yellow Pepper in Nigeria"."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from wiredraw import Sheet, GREY, INK

s = Sheet(scale=7.0, origin=(228, 250))
P = s.p
DZ = 30.0                          # plots drawn to no reported size: no dimensions given
PLOTS = ((0.0, 20.0), (24.0, 44.0))  # the two plots the reported farmer began with


def plant(x, z, sick=False):
    a = P(x, 0, z)
    s.line(a, (a[0], a[1] - 6), 0.7, GREY if not sick else INK)
    s.circle((a[0] - 2.4, a[1] - 7), 2.2, 0.6 if not sick else 0.9, GREY if not sick else INK)
    s.circle((a[0] + 2.4, a[1] - 8), 2.2, 0.6 if not sick else 0.9, GREY if not sick else INK)


# ---- 1 pepper plots: outline, rows and plants
for x0, x1 in PLOTS:
    s.wpoly([(x0, 0, 0), (x1, 0, 0), (x1, 0, DZ), (x0, 0, DZ)], w=1.3)
    for x in [x0 + 2.0 + 4 * i for i in range(5)]:
        s.wline((x, 0, 1.0), (x, 0, DZ - 1.0), w=0.4, col=GREY)
        for z in [3.0 + 4 * k for k in range(7)]:
            if not (x == 10.0 and z == 27.0):
                plant(x, z)
s.keynote(1, (P(44, 0, 6)[0] + 6, P(44, 0, 6)[1] + 44), P(42, 0, 6))

# ---- 2 the sick plant, checked with the device -> detail A
plant(10.0, 27.0, sick=True)
pa = P(10.0, 0, 27.0)
s.marker("A", (pa[0] - 40, pa[1] + 34))
s.line((pa[0] - 32, pa[1] + 27), (pa[0] - 4, pa[1] + 3), 0.6)
s.keynote(2, (pa[0] + 40, pa[1] + 34), (pa[0] + 3, pa[1] + 2))

# ---- DETAIL A: leaf, device, solar power, answer
s.detail_frame(520, 34, 242, 390, "A", "Leaf held to the device")
# pepper leaf with spots and a curled edge (leaf coil, leaf blight are the reported diseases)
lx, ly = 590, 150
leaf = [(lx - 36, ly + 50), (lx - 34, ly + 10), (lx - 14, ly - 26), (lx + 10, ly - 40),
        (lx + 22, ly - 14), (lx + 18, ly + 20), (lx - 6, ly + 44)]
s.pline(leaf + [leaf[0]], 1.1)
s.line((lx - 36, ly + 50), (lx + 8, ly - 32), 0.7)
for t in (0.3, 0.5, 0.7):
    mx, my = lx - 36 + 44 * t, ly + 50 - 82 * t
    s.line((mx, my), (mx + 14, my + 6), 0.5, GREY)
    s.line((mx, my), (mx - 10, my - 8), 0.5, GREY)
s.pline([(lx + 18, ly + 20), (lx + 26, ly + 26), (lx + 22, ly + 34), (lx + 14, ly + 28)], 0.8)
for sp in ((lx - 18, ly + 12), (lx - 4, ly + 2), (lx - 22, ly + 30), (lx + 6, ly - 14)):
    s.circle(sp, 2.6, 0.7)
s.line((lx - 36, ly + 50), (lx - 48, ly + 66), 1.0)
s.keynote(2, (lx - 40, ly - 50), (lx - 14, ly - 24))

# device: housing form not reported, shown dashed; Raspberry Pi board inside
dx, dy = 652, 96
s.rect(dx, dy, 92, 110, 0.8, GREY, rx=6)
s.out[-1] = s.out[-1].replace('/>', ' stroke-dasharray="3 3"/>')
bx, by = dx + 12, dy + 22
s.rect(bx, by, 68, 46, 1.0, rx=2)
for i in range(10):
    s.circle((bx + 8 + i * 5.6, by + 5), 1.1, 0.5)
s.rect(bx + 22, by + 16, 18, 18, 0.8)
s.rect(bx + 48, by + 22, 14, 18, 0.7)
s.text(dx + 46, dy + 90, "Raspberry Pi", 8.5, GREY, "middle")
s.text(dx + 46, dy + 101, "offline", 8.5, GREY, "middle")
for yy in (dy + 30, dy + 56, dy + 82):
    s.line((dx - 4, yy), (lx + 24, ly - 10 + (yy - dy - 56) * 0.6), 0.5, GREY, "2 4")
s.keynote(3, (dx + 46, dy - 24), (dx + 46, dy))

# solar power (panel size and placement not reported)
sx, sy = 640, 268
s.poly([(sx, sy + 40), (sx + 30, sy), (sx + 112, sy), (sx + 82, sy + 40)], 1.0)
for k in range(1, 4):
    t = k / 4
    s.line((sx + 30 * (1 - t) + 0, sy + 40 * (1 - t)), (sx + 112 - 30 * t, sy + 40 * (1 - t)), 0.5, GREY)
for k in range(1, 5):
    t = k / 5
    s.line((sx + 82 * t, sy + 40), (sx + 30 + 82 * t, sy), 0.5, GREY)
s.pline([(dx + 70, dy + 110), (dx + 70, sy + 8)], 0.7)
s.keynote(4, (sx - 26, sy + 22), (sx + 14, sy + 22))

# answer in the farmer's own dialect (spoken or written: not reported)
ax, ay = 548, 340
s.rect(ax, ay, 138, 40, 0.9, rx=8)
s.pline([(ax + 112, ay), (ax + 120, ay - 14), (ax + 124, ay)], 0.9)
s.text(ax + 12, ay + 17, "answer in her", 9, INK)
s.text(ax + 12, ay + 30, "own dialect", 9, INK)
s.keynote(5, (ax + 164, ay + 22), (ax + 138, ay + 22))

# ---- legend, notes, flow, title
end = s.legend([
    (1, "Nsukka Yellow Pepper plots", ["One reported farmer grew from two plots", "to fifteen. Plot sizes not reported."]),
    (2, "Sick leaf", ["Held up to the device. Local names: Nkeroaka", "(leaf coil) and 'Ebola' (leaf blight)."]),
    (3, "Disease-detection device", ["Lightweight; YOLOv11n model runs offline on", "a Raspberry Pi, no cloud. Housing not described."]),
    (4, "Solar power", ["The system is solar-powered.", "Panel size and mounting not reported."]),
    (5, "Answer in own dialect", ["Dialect not named. SMS alerts for farmers", "without smartphones: in development, not drawn."]),
], y=48)
s.notes("Reported", [
    "Farmers labelled thousands of pepper leaf images",
    "Women formed a cooperative; farms grew from 1 to 4 ha",
    "  during the project (brief; unit unclear)",
    "Field survey: Eziani community, 243 respondents",
    "85% of women interviewed faced obstacles to land",
], y=end + 10)

s.flow([
    ["Farmers label", "pepper leaf images"],
    ["Sick leaf", "held up to", "the device"],
    ["YOLOv11n on", "Raspberry Pi,", "offline, solar"],
    ["Answer", "in the farmer's", "own dialect"],
    ["Super farmers and", "extension agents", "help choose treatment"],
    ["Scans feed data", "that works for", "the cooperative"],
], y=612, x1=1170)

s.title_block(5, "Offline pepper-leaf disease check",
              "Enugu State, Nigeria (Nsukka Agricultural Zone) · AI4NYP+, led by Prof. Chinenye Anyadike, APWEN",
              ["Sources: ATPS, “From soil to scale” (AI4AFS+);",
               "ATPS Technopolicy Brief 86 (IDRC and Sida co-funded)"], date="December 2026")

out = os.path.join(os.path.dirname(__file__), "..", "05-nsukka-pepper.svg")
print(s.save(out))

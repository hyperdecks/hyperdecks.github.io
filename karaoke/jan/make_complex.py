"""Draws img/everything.png: the CHI '24 architecture figure (img/seven-steps.png) in the middle, surrounded by more pods,
containers, numbered steps and crossing arrows. Every label is a term from Jan Grau's papers."""
import math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
random.seed(7)
W, H = 3600, 1800
PURPLE, YELLOW, SALMON, INK = (124, 77, 255), (255, 192, 0), (244, 177, 131), (30, 30, 30)
F = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf", s)
im = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(im)

core = Image.open(HERE / "img/seven-steps.png").convert("RGB")
cx, cy = (W - core.width) // 2, (H - core.height) // 2
core_box = (cx, cy, cx + core.width, cy + core.height)


def centred(text, box, font, fill):
    x0, y0, x1, y1 = box
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) > (x1 - x0) - 24 and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    lh = font.size * 1.1
    y = (y0 + y1) / 2 - lh * len(lines) / 2
    for ln in lines:
        d.text(((x0 + x1) / 2 - d.textlength(ln, font=font) / 2, y), ln, font=font, fill=fill)
        y += lh


def hexagon(x, y, r, label):
    pts = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    d.polygon(pts, fill=PURPLE)
    centred(label, (x - r, y - r, x + r, y + r), F(48), "white")
    return (x, y)


def container(x, y, label, w=210, h=150):
    w = max(w, max(d.textlength(t, font=F(34)) for t in label.split()) + 40)
    d.rectangle((x + 8, y + 8, x + w + 8, y + h + 8), fill=(200, 200, 200))
    d.rectangle((x, y, x + w, y + h), fill=PURPLE)
    centred(label, (x, y, x + w, y + h), F(34), "white")
    return (x + w / 2, y + h / 2)


def note(x, y, label, w=200, h=130, fill="white"):
    d.rectangle((x, y, x + w, y + h), fill=fill, outline=PURPLE, width=4)
    centred(label, (x, y, x + w, y + h), F(30), INK)
    return (x + w / 2, y + h / 2)


def badge(x, y, n):
    d.ellipse((x - 42, y - 42, x + 42, y + 42), fill=YELLOW, outline=(230, 160, 0), width=4)
    f = F(52 if len(n) < 3 else 38)
    d.text((x - d.textlength(n, font=f) / 2, y - 30), n, font=f, fill="white")


def arrow(a, b, dashed=False, col=PURPLE, width=5):
    (x0, y0), (x1, y1) = a, b
    if dashed:
        n = int(math.dist(a, b) // 30)
        for i in range(0, n, 2):
            p, q = i / n, min((i + 1) / n, 1)
            d.line((x0 + (x1 - x0) * p, y0 + (y1 - y0) * p, x0 + (x1 - x0) * q, y0 + (y1 - y0) * q), fill=col, width=width)
    else:
        d.line((x0, y0, x1, y1), fill=col, width=width)
    ang = math.atan2(y1 - y0, x1 - x0)
    tip = [(x1, y1), (x1 - 34 * math.cos(ang - .4), y1 - 34 * math.sin(ang - .4)), (x1 - 34 * math.cos(ang + .4), y1 - 34 * math.sin(ang + .4))]
    d.polygon(tip, fill=col)


# the new parts, left and right of the original figure (drawn twice: under and over the arrows)
def draw_nodes():
    nodes = []
    nodes.append(hexagon(260, 330, 180, "Empa Pod"))
    nodes.append(hexagon(560, 1420, 170, "Supplier Pod"))
    nodes.append(hexagon(3330, 380, 170, "SAKE Pod"))
    nodes.append(hexagon(3080, 1450, 190, "LCA Pod"))
    left = [("Secure Multi-Party Computation", 80, 620), ("ERP System", 380, 820), ("Life Cycle Assessment", 60, 1040),
            ("Known Concepts", 520, 100), ("RDFa in PDF", 820, 1560), ("Urban Mine", 120, 1620), ("AtomicData", 700, 560)]
    right = [("PDF.js", 2780, 120), ("Metal Wheel of Recycling", 3100, 700), ("ROBOT", 2650, 1580), ("SPARQL", 3380, 1080),
             ("WebhookChannel", 2620, 760), ("EYE Reasoner", 2900, 980), ("Gazeformer", 2600, 560)]
    for label, x, y in left + right:
        nodes.append(container(x, y, label))
    notes = [("300ms fixation", 330, 600), ("Break: all gazes private", 830, 300), ("World Resources Institute", 270, 1250),
             ("idiosyncratic nomenclature", 2700, 400), ("inconsistent concept definitions", 3360, 1600),
             ("ChatGPT v3.5", 2580, 1180), ("Possible Action: bring screwdriver", 860, 1060), ("Desire: Maintenance", 3250, 150)]
    for label, x, y in notes:
        nodes.append(note(x, y, label, fill=(253, 228, 212) if "Desire" in label or "ChatGPT" in label else "white"))

    return nodes


nodes = draw_nodes()
# arrows everywhere, many of them straight through the original figure
core_points = [(cx + 120, cy + 600), (cx + 650, cy + 650), (cx + 400, cy + 550), (cx + 980, cy + 120), (cx + 1000, cy + 950),
               (cx + 1250, cy + 600)]
for i, a in enumerate(nodes):
    for b in random.sample(nodes + core_points, 2):
        if a != b:
            arrow(a, b, dashed=(i % 3 == 0), col=PURPLE if i % 4 else (0, 128, 47))
for p in core_points:
    arrow(random.choice(nodes), p, dashed=True, col=(0, 128, 47))

im.paste(core, (cx, cy))                         # the original figure on top of the arrows, then a few arrows over it
for _ in range(9):
    arrow(random.choice(nodes), random.choice(nodes), dashed=True, col=(235, 105, 105), width=4)
draw_nodes()

# screwdrivers in odd places
sd = Image.open(HERE / "img/screwdriver.png").convert("RGBA")
for (x, y, r, s) in [(140, 860, 35, 1.0), (2620, 1350, -60, .8), (1000, 1700, 10, .7), (3420, 860, 120, .9), (1500, 60, -15, .6)]:
    t = sd.resize((int(sd.width * s), int(sd.height * s))).rotate(r, expand=True)
    im.paste(t, (x, y), t)

for n, (x, y) in {"8": (420, 220), "9": (3460, 540), "3b": (930, 760), "4½": (2720, 1080), "0": (180, 1500), "11": (3260, 1300),
                  "12": (720, 1270), "−1": (2600, 260), "7b": (3500, 1500), "13": (1080, 1460), "0 ": (2880, 1720), "10": (60, 450)}.items():
    badge(x, y, n)

im.save(HERE / "img/everything.png")
print(im.size)

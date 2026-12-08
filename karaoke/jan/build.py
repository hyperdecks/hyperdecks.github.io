"""Builds deck.json: every text is a verbatim statement from Jan Grau's papers; the slides are over-animated on purpose.
Canvas units: x, y, w, h in U (1% of the slide width; the slide is 100 x 56.25 U)."""
import json
from pathlib import Path

GREEN, SALMON, TEAL, WHITE = "#00802F", "#EB6969", "#73A5AF", "#FFFFFF"
CHI = "Grau, Mayer, Strecker, Garcia, Bektaş: Gaze-based Opportunistic Privacy-preserving Human-Agent Collaboration. CHI EA '24"
DASHBOARD_URL = "https://dashboard.invalid/"   # make.sh points the frame at the local dashboard.html
SAKE = "Grau, Garcia, Mayer: SAKE: A Semantic Authoring and Annotation Tool for Knowledge Extraction. SEMANTiCS 2024"
JCP = "Boga, Grau, Roesslein, Francisco Morgado, Remmen: A semantic knowledge graph for mapping composition and recoverability of end-of-life products. J. Cleaner Production 2026"


def tx(t, sz=2.0, al="l", a="t", c=None, b=False):
    r = {"t": t, "sz": sz}
    if c:
        r["c"] = c
    if b:
        r["b"] = True
    return {"p": [{"al": al, "r": [r]}], "a": a, "i": [0.4, 0.2, 0.4, 0.2]}


def text(t, x, y, w, h, s=0, an=(), **kw):
    it = {"k": "shape", "g": "rect", "x": x, "y": y, "w": w, "h": h, "tx": tx(t, **kw)}
    return opt(it, s, an)


def box(t, x, y, w, h, fill=GREEN, s=0, an=(), g="roundRect", rot=None, **kw):
    it = {"k": "shape", "g": g, "x": x, "y": y, "w": w, "h": h, "fill": fill,
          "tx": tx(t, c=WHITE, al="c", a="m", **kw)}
    if rot:
        it["rot"] = rot
    return opt(it, s, an)


def pic(src, alt, x, y, w, h, s=0, an=(), shadow=False):
    return opt({"k": "pic", "src": src, "alt": alt, "x": x, "y": y, "w": w, "h": h, "shadow": shadow}, s, an)


def opt(it, s, an):
    if s:
        it["s"] = s
    if an:
        it["an"] = list(an)
    return it


# effects: "s" is the step (0 plays when the slide opens), "d" the delay and "dur" the duration in ms
def fin(s, d=0, dur=500):
    return {"k": "in", "fx": "fade", "s": s, "d": d, "dur": dur}


def fout(s, d=0, dur=500):
    return {"k": "out", "fx": "fade", "s": s, "d": d, "dur": dur}


def fly(s, frm, d=0, dur=900, bounce=True):
    """Flies in from an offset (U) and, with bounce, overshoots and settles."""
    x, y = frm
    pts = [[x, y], [0, 0]] + ([[-x * .06, -y * .06], [0, 0], [x * .02, y * .02], [0, 0]] if bounce else [])
    return {"k": "path", "s": s, "d": d, "dur": dur, "pts": pts}


def path(s, pts, d=0, dur=1200):
    return {"k": "path", "s": s, "d": d, "dur": dur, "pts": pts}


def spin(s, by=360, d=0, dur=900):
    return {"k": "rot", "s": s, "d": d, "dur": dur, "by": by}


SCREWDRIVER_ALT = "A red screwdriver"
STEPS_ALT = ("Architecture diagram with numbered steps 0 to 7: an employee with a head-mounted display gazes at a screwdriver; "
             "a user pod and a company pod with purple containers for gaze, N3 rules, work calendar, abilities and possible actions; "
             "Koreografeye; autonomous agents; a packaging machine and a welding robot")
EVERYTHING_ALT = ("The architecture diagram with steps 0 to 7, surrounded by many more purple pods and containers (Empa Pod, Supplier Pod, "
                  "SAKE Pod, LCA Pod, Secure Multi-Party Computation, ERP System, Life Cycle Assessment, Known Concepts, AtomicData, PDF.js, "
                  "WebhookChannel, EYE Reasoner, Gazeformer, Metal Wheel of Recycling, ROBOT, SPARQL, Urban Mine, RDFa in PDF), notes, "
                  "yellow step numbers such as 3b, 4½, 7b, -1 and 13, red screwdrivers, and dozens of crossing solid and dashed arrows")
EYES_ALT = "A drawn pair of eyes on a workshop floor, with yellow dashed lines of sight leading to a red screwdriver on a workbench"


def screwdriver(steps, y=49):
    """The screwdriver crosses the slide, once per given step, along a wobbly path."""
    an = []
    for k in steps:
        an.append(path(k, [[-30, 0], [20, -6], [45, 4], [70, -8], [96, 0], [-30, 0]], dur=2400))
        an.append(spin(k, 720, dur=2400))
    return pic("img/screwdriver.png", SCREWDRIVER_ALT, 0, y, 12, 4.4, s=steps[0], an=an)


slides = [
    {
        "layout": "title",
        "title": "Gaze as a Proxy for Intent",
        "subtitle": "To Adrian, Luka and Lukas for accompany me on this journey.",
        "presenters": ["Jan Grau"],
        "affiliation": ["University of St. Gallen", "St.Gallen, Switzerland"],
        "style": "slanted",
        "picture": {"image": "img/screwdriver-notification.jpg",
                    "alt": "Workbench with a red screwdriver; a drawn pair of eyes looks at it, and a speech bubble from the screwdriver says: "
                           "You're on your way to the welding robot. I'm needed there as well!"},
    },
    {
        "layout": "canvas",
        "title": "",
        "transition": {"k": "fade", "dur": 1000},
        "source": CHI,
        "items": [
            text("This should explain everything easily.", 7.4, 3.5, 85, 6, sz=3.2,
                 an=[fin(0, d=1600, dur=400), fly(0, (0, -30), d=1600)]),
            pic("img/everything.png", EVERYTHING_ALT, 10, 10.5, 80, 40,
                an=[fly(0, (0, 60), dur=1600), spin(0, 360, dur=1600),
                    path(1, [[0, 0], [1.5, 0], [-1.5, 0], [1.5, 0], [-1.5, 0], [0, 0]], dur=500), spin(1, 720, d=500, dur=1500)]),
            screwdriver([0, 1], y=50),
            box("we did something very different", 8, 12, 84, 34, fill="#E00000", g="rect", sz=5.5, b=True, s=2,
                an=[fin(2, dur=150), fly(2, (0, -70), dur=1100), spin(2, 720, dur=1100),
                    path(2, [[0, 0], [1.5, 0], [-1.5, 0], [1.5, 0], [-1.5, 0], [0, 0]], d=1150, dur=500)]),
        ],
    },
    {
        "layout": "web",
        "title": "Let me show you a simple demo",
        "url": DASHBOARD_URL,
        "transition": {"k": "fade", "dur": 600},
        "source": SAKE,
    },
    {
        "layout": "canvas",
        "title": "",
        "transition": {"k": "morph", "dur": 1400},
        "source": CHI,
        "items": [
            *[text(t, x, y, w, 6, sz=3.4, al="r", an=[fin(0, d=i * 350, dur=200), fly(0, frm, d=i * 350, dur=900), spin(0, r, d=i * 350, dur=900)])
              for i, (t, x, y, w, frm, r) in enumerate([
                  ("\"... drug consumption habits,", 40, 3, 56, (60, -20), 0),
                  ("emotional state,", 40, 9, 56, (-80, 0), 360),
                  ("skills and abilities,", 40, 15, 56, (0, 50), 0),
                  ("fears,", 40, 21, 56, (70, 30), -720),
                  ("interests,", 40, 27, 56, (-60, -40), 0),
                  ("and sexual preferences\"", 40, 33, 56, (0, -60), 1080)])],
            pic("img/eyes-screwdriver.jpg", EYES_ALT, 4, 8, 32, 12.4, shadow=True,
                an=[path(0, [[0, 0], [10, 2], [-10, -2], [0, 0]], d=2200, dur=1200)]),
            text("Thank you!", 4, 25, 34, 14, sz=5.5, al="c", a="m", b=True, s=1,
                 an=[fin(1, dur=200), fly(1, (0, 50), dur=1200), spin(1, 1080, dur=1200)]),
            text("Grau, Mayer, Strecker, Garcia, Bektaş, CHI EA '24", 40, 40, 56, 4, sz=1.6, al="r", s=2,
                 an=[fin(2, dur=600), spin(2, 1440, dur=2000)]),
            screwdriver([1], y=47),
        ],
    },
]

deck = {"title": "Gaze as a Proxy for Intent", "lang": "en", "slides": slides}
Path(__file__).with_name("deck.json").write_text(json.dumps(deck, indent=1, ensure_ascii=False) + "\n")

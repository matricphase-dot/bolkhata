#!/usr/bin/env python3
"""Generate a small, text-first 16:9 PDF pitch deck using only Python stdlib."""
from pathlib import Path
import textwrap

OUT = Path(__file__).with_name("pitch-deck.pdf")
W, H = 960, 540

COLORS = {
    "ink": (0.10, 0.17, 0.14),
    "muted": (0.38, 0.46, 0.41),
    "paper": (0.96, 0.97, 0.94),
    "white": (1.00, 1.00, 1.00),
    "green": (0.08, 0.31, 0.23),
    "green2": (0.13, 0.42, 0.30),
    "mint": (0.82, 0.94, 0.63),
    "pale": (0.91, 0.95, 0.88),
    "gold": (0.89, 0.64, 0.26),
    "palegold": (0.99, 0.95, 0.86),
    "blue": (0.26, 0.47, 0.58),
    "paleblue": (0.90, 0.94, 0.96),
    "line": (0.87, 0.90, 0.86),
}


def pdf_escape(value):
    """Return ASCII-safe PDF literal text."""
    value = str(value)
    replacements = {
        "\u2019": "'", "\u2018": "'", "\u201c": '"', "\u201d": '"',
        "\u2013": "-", "\u2014": "-", "\u2022": "-", "\u2192": "->",
        "\u2265": ">=", "\u2264": "<=", "\u00a0": " ", "\u20b9": "INR",
    }
    for old, new in replacements.items():
        value = value.replace(old, new)
    value = value.encode("ascii", "replace").decode("ascii")
    return value.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


class Canvas:
    def __init__(self):
        self.parts = []

    def rect(self, x, y, w, h, color, stroke=None, line_width=1):
        r, g, b = color
        self.parts.append(f"q {r:.3f} {g:.3f} {b:.3f} rg {x} {y} {w} {h} re f Q")
        if stroke:
            sr, sg, sb = stroke
            self.parts.append(f"q {sr:.3f} {sg:.3f} {sb:.3f} RG {line_width} w {x} {y} {w} {h} re S Q")

    def line(self, x1, y1, x2, y2, color, width=1):
        r, g, b = color
        self.parts.append(f"q {r:.3f} {g:.3f} {b:.3f} RG {width} w {x1} {y1} m {x2} {y2} l S Q")

    def text(self, x, y, value, size=12, color=None, bold=False):
        color = color or COLORS["ink"]
        r, g, b = color
        font = "F2" if bold else "F1"
        self.parts.append(
            f"BT /{font} {size} Tf {r:.3f} {g:.3f} {b:.3f} rg 1 0 0 1 {x} {y} Tm ({pdf_escape(value)}) Tj ET"
        )

    def paragraph(self, x, y, value, width=62, size=12, color=None, leading=None, bold=False):
        leading = leading or size * 1.42
        # Wrap each explicit paragraph, preserving intentional breaks.
        for block in str(value).split("\n"):
            lines = textwrap.wrap(block, width=width, break_long_words=False, break_on_hyphens=False) or [""]
            for line in lines:
                self.text(x, y, line, size=size, color=color, bold=bold)
                y -= leading
        return y

    def label(self, x, y, value, color=None):
        self.text(x, y, value.upper(), size=9, color=color or COLORS["green2"], bold=True)

    def footer(self, page, dark=False):
        color = (0.78, 0.87, 0.80) if dark else (0.48, 0.56, 0.50)
        self.line(56, 40, 904, 40, (0.28, 0.44, 0.35) if dark else COLORS["line"], 0.7)
        self.text(58, 22, "BOLKHATA  /  ROUND 2 PROTOTYPE", 8, color, True)
        self.text(873, 22, f"{page:02d} / 05", 8, color, True)

    def header(self, kicker, title, subtitle=""):
        self.label(58, 493, kicker)
        self.text(58, 458, title, size=27, color=COLORS["ink"], bold=True)
        if subtitle:
            self.text(58, 435, subtitle, size=11, color=COLORS["muted"])

    def bytes(self):
        return ("\n".join(self.parts) + "\n").encode("ascii")


def new_light_slide(kicker, title, subtitle=""):
    c = Canvas()
    c.rect(0, 0, W, H, COLORS["paper"])
    c.header(kicker, title, subtitle)
    return c


def card(c, x, y, w, h, title, tint=None, accent=None):
    c.rect(x, y, w, h, tint or COLORS["white"], stroke=COLORS["line"], line_width=0.8)
    c.rect(x, y + h - 5, w, 5, accent or COLORS["green2"])
    c.text(x + 18, y + h - 31, title, size=14, color=COLORS["ink"], bold=True)


def build_slides():
    slides = []

    # Slide 1 - Cover and one-line product.
    c = Canvas()
    c.rect(0, 0, W, H, COLORS["green"])
    c.rect(720, 0, 240, H, (0.10, 0.36, 0.27))
    c.rect(748, 82, 160, 3, COLORS["mint"])
    c.rect(748, 97, 120, 3, (0.35, 0.65, 0.43))
    c.rect(748, 112, 82, 3, (0.44, 0.70, 0.48))
    c.label(62, 474, "Build for Bharat  /  Round 2", COLORS["mint"])
    c.text(62, 395, "BolKhata", size=54, color=COLORS["white"], bold=True)
    c.paragraph(64, 352, "A voice-first daily khata for street vendors and tiny shops.", width=46, size=21, color=(0.91, 0.96, 0.90), leading=29, bold=True)
    c.text(64, 260, "THEME", size=9, color=COLORS["mint"], bold=True)
    c.text(64, 240, "Livelihoods and small business", size=14, color=COLORS["white"], bold=True)
    c.text(64, 188, "ONE CORE FLOW", size=9, color=COLORS["mint"], bold=True)
    c.text(64, 164, "SPEAK  ->  REVIEW  ->  CONFIRM  ->  RECALL", size=15, color=COLORS["white"], bold=True)
    c.paragraph(64, 109, "A prototype concept. User interviews and pilot outcomes are not yet claimed.", width=68, size=10, color=(0.80, 0.89, 0.82), leading=14)
    c.footer(1, dark=True)
    slides.append(c)

    # Slide 2 - Problem and users.
    c = new_light_slide("01  /  Problem and users", "A small entry can be hard to find later", "A focused hypothesis for a first Mumbai pilot - not a claim that research is complete.")
    card(c, 58, 122, 402, 278, "The problem", tint=COLORS["white"], accent=COLORS["gold"])
    c.paragraph(78, 352, "Street vendors and tiny shops handle daily cash sales and customer credit (udhaar). While serving a queue, stopping to fill a phone form adds friction. A handwritten credit note can also be difficult to search later.", width=53, size=13, color=COLORS["ink"], leading=19)
    c.paragraph(78, 222, "Working hypothesis: the most painful moment is recording and later retrieving a small customer balance.", width=53, size=11, color=COLORS["muted"], leading=16)
    card(c, 482, 122, 420, 278, "Who we start with", tint=COLORS["white"], accent=COLORS["green2"])
    c.label(504, 350, "First user")
    c.paragraph(504, 329, "Owner-operators of street stalls or tiny shops who regularly let repeat customers pay later.", width=48, size=12, color=COLORS["ink"], leading=17)
    c.label(504, 262, "Pilot target")
    c.paragraph(504, 241, "5-10 sellers in one Mumbai neighborhood. This is a target to test, not a number of users already reached.", width=48, size=12, color=COLORS["ink"], leading=17)
    c.label(504, 174, "Scale reference - not TAM")
    c.paragraph(504, 153, "PIB reported nearly 63 lakh street vendors had benefited from PM-SVANidhi by March 2024. This is a population reference, not an estimate of BolKhata's addressable market.", width=48, size=10, color=COLORS["muted"], leading=14)
    c.text(58, 82, "Source: PIB, 15 Mar 2024, PRID 1963799 - pib.gov.in/Pressreleaseshare.aspx?PRID=1963799", size=8, color=COLORS["muted"])
    c.footer(2)
    slides.append(c)

    # Slide 3 - Core flow.
    c = new_light_slide("02  /  The product", "One useful voice flow, end to end", "The seller stays in control: the app proposes a ledger entry; the seller confirms it.")
    cards = [
        (58, "1. Speak", "Say: 'Rafiq ko 500 rupaye udhaar, Friday ko yaad dilana.' Use the mic or the typed fallback."),
        (274, "2. Review", "Show entry type, customer, amount and reminder date in an editable confirmation. Ask if a key field is missing."),
        (490, "3. Confirm", "Only after confirmation, save the entry in this browser and update the outstanding balance and reminder list."),
        (706, "4. Recall", "Ask 'Who still owes me money?' and hear or read a short answer from saved demo entries."),
    ]
    for x, title, body in cards:
        card(c, x, 181, 196, 242, title, tint=COLORS["white"], accent=COLORS["green2"])
        c.paragraph(x + 17, 367, body, width=26, size=11, color=COLORS["ink"], leading=16)
    c.rect(58, 91, 844, 55, COLORS["pale"])
    c.text(76, 123, "Trust rule", size=10, color=COLORS["green"], bold=True)
    c.text(76, 104, "Never silently save an uncertain amount, customer, or due date. Let the seller correct the draft first.", size=11, color=COLORS["ink"])
    c.footer(3)
    slides.append(c)

    # Slide 4 - Dependencies and risk.
    c = Canvas()
    c.rect(0, 0, W, H, COLORS["ink"])
    c.label(58, 493, "03  /  Dependencies and trust", COLORS["mint"])
    c.text(58, 458, "No secret keys. Clear fallbacks.", size=27, color=COLORS["white"], bold=True)
    c.text(58, 435, "A prototype architecture designed to start simply.", size=11, color=(0.77, 0.85, 0.79))
    c.rect(58, 130, 500, 275, (0.15, 0.25, 0.20))
    c.label(80, 374, "What it depends on", COLORS["mint"])
    c.paragraph(80, 344, "Client: plain HTML, CSS, and JavaScript, served by Nginx in Docker.\n\nVoice: browser Web Speech recognition when supported; mic permission and network availability may be required.\n\nData: browser localStorage for the prototype. No account, database, paid model, or secret key is needed to open the app.", width=58, size=11, color=COLORS["white"], leading=16)
    c.rect(588, 130, 314, 275, (0.15, 0.25, 0.20))
    c.label(610, 374, "If something fails", COLORS["mint"])
    c.paragraph(610, 344, "Speech service unavailable? Use the typed fallback.\n\nBrowser data cleared? Demo entries are lost; there is no sync or backup.\n\nMisheard money detail? Read it back, require confirmation, and allow correction.\n\nPrivacy: browser speech may use the browser's network service. Use fictional demo data only.", width=34, size=11, color=COLORS["white"], leading=16)
    c.text(58, 86, "Scope boundary: not production bookkeeping, payment collection, or financial advice.", size=10, color=(0.77, 0.85, 0.79))
    c.footer(4, dark=True)
    slides.append(c)

    # Slide 5 - Launch and measurable targets.
    c = new_light_slide("04  /  Pilot and launch", "Test the workflow before scaling", "Targets to learn from - not results already measured.")
    card(c, 58, 142, 390, 268, "First 30 days", tint=COLORS["white"], accent=COLORS["green2"])
    c.label(80, 361, "01  Learn")
    c.paragraph(80, 340, "Speak with 5-10 local sellers about their current udhaar notes, languages, privacy expectations, and moments when an entry gets missed.", width=48, size=11, color=COLORS["ink"], leading=16)
    c.label(80, 266, "02  Test")
    c.paragraph(80, 245, "Observe a seller using the voice-entry and balance-retrieval flow. Record actual completion time and corrections; do not claim test outcomes before running the pilot.", width=48, size=11, color=COLORS["ink"], leading=16)
    c.label(80, 184, "03  Iterate")
    c.paragraph(80, 163, "Fix common errors and retest. Seek local market partners only if sellers show real interest.", width=48, size=11, color=COLORS["ink"], leading=16)
    card(c, 470, 142, 432, 268, "Success signals and main risk", tint=COLORS["white"], accent=COLORS["gold"])
    c.label(492, 361, "Pilot targets")
    c.paragraph(492, 340, "- At least 8 of 10 test phrases interpreted with the right transaction details on first pass.\n\n- At least 4 of 5 sellers retrieve a balance without help in under 30 seconds.", width=50, size=11, color=COLORS["ink"], leading=16)
    c.label(492, 248, "Main risk")
    c.paragraph(492, 227, "A wrong name, amount, or date can damage trust. Mitigate with read-back, confirmation, easy edits, fictional data in demos, and user testing before real records.", width=50, size=11, color=COLORS["ink"], leading=16)
    c.rect(58, 83, 844, 36, COLORS["palegold"])
    c.text(74, 97, "Launch path: validate locally -> improve the core flow -> grow only if sellers choose to keep using it.", size=10, color=COLORS["ink"], bold=True)
    c.footer(5)
    slides.append(c)

    return slides


def write_pdf(slides, out_path):
    objects = []
    objects.append(b"<< /Type /Catalog /Pages 2 0 R >>")
    page_ids = [5 + i * 2 for i in range(len(slides))]
    kids = " ".join(f"{pid} 0 R" for pid in page_ids)
    objects.append(f"<< /Type /Pages /Kids [{kids}] /Count {len(slides)} >>".encode("ascii"))
    objects.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
    objects.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")

    for index, canvas in enumerate(slides):
        page_id = page_ids[index]
        content_id = page_id + 1
        stream = canvas.bytes()
        page = (
            f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W} {H}] "
            f"/Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents {content_id} 0 R >>"
        ).encode("ascii")
        content = f"<< /Length {len(stream)} >>\nstream\n".encode("ascii") + stream + b"endstream"
        while len(objects) < page_id - 1:
            objects.append(b"<< >>")
        objects.append(page)
        objects.append(content)

    data = bytearray(b"%PDF-1.4\n%BolKhata text-first deck\n")
    offsets = [0]
    for obj_num, body in enumerate(objects, start=1):
        offsets.append(len(data))
        data.extend(f"{obj_num} 0 obj\n".encode("ascii"))
        data.extend(body)
        data.extend(b"\nendobj\n")
    xref_start = len(data)
    data.extend(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
    data.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        data.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    data.extend(
        f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref_start}\n%%EOF\n".encode("ascii")
    )
    out_path.write_bytes(data)


if __name__ == "__main__":
    write_pdf(build_slides(), OUT)
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")

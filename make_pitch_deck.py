#!/usr/bin/env python3
"""Generate a small, text-first 16:9 PDF pitch deck using only Python stdlib."""
from pathlib import Path
import textwrap

OUT = Path(__file__).with_name("pitch-deck.pdf")
W, H = 960, 540
QR_URL = "https://bolkhata-dusky.vercel.app/"
# QR Code matrix for QR_URL (OpenCV-encoded and decoder-verified); update both together if the URL changes.
QR_MATRIX = (
    "000000000000000000000000000000000",
    "000000000000000000000000000000000",
    "001111111010101111011100111111100",
    "001000001001111100101000100000100",
    "001011101011100000100100101110100",
    "001011101011101011010110101110100",
    "001011101010011010111100101110100",
    "001000001000110101111110100000100",
    "001111111010101010101010111111100",
    "000000000000101001110110000000000",
    "001111001010111101111001001110100",
    "001011100100101111001111111000100",
    "000010011001111100111000101011000",
    "001111010101100001001000101000100",
    "001110001011101010010010000110000",
    "001011100111011011011100100011100",
    "001010111010110100110110100011100",
    "001101110101110011001010010001000",
    "001000001000101010101001011101000",
    "000110110101100011000011010111000",
    "001011011100000111011000010010000",
    "000011100010110110011000001010000",
    "001100011101100110011111111110000",
    "000000000011000000101010001111100",
    "001111111000100010111110101101000",
    "001000001001011110101010001100000",
    "001011101000110001010011111011000",
    "001011101010110101100111011100100",
    "001011101010101010101010010010100",
    "001000001010101100101011000101000",
    "001111111011110001000011010001000",
    "000000000000000000000000000000000",
    "000000000000000000000000000000000",
)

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

    def qr_code(self, x, y, size, matrix=QR_MATRIX, quiet_modules=4):
        """Draw a high-contrast, vector QR code with a scanner-safe quiet zone."""
        rows = tuple(matrix)
        count = len(rows)
        if not count or any(len(row) != count or set(row) - {"0", "1"} for row in rows):
            raise ValueError("QR matrix must be a square grid of zeroes and ones")
        module = size / (count + 2 * quiet_modules)
        self.rect(x, y, size, size, COLORS["white"])
        for row_index, row in enumerate(rows):
            for col_index, bit in enumerate(row):
                if bit == "1":
                    module_x = x + (quiet_modules + col_index) * module
                    module_y = y + size - (quiet_modules + row_index + 1) * module
                    self.rect(module_x, module_y, module, module, (0.0, 0.0, 0.0))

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
        self.text(873, 22, f"{page:02d} / 06", 8, color, True)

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
    c.rect(742, 220, 196, 238, COLORS["white"])
    c.text(758, 441, "LIVE PROTOTYPE", size=9, color=COLORS["green"], bold=True)
    c.qr_code(758, 270, 164)
    c.text(758, 252, "SCAN TO TRY", size=8, color=COLORS["green"], bold=True)
    c.text(758, 236, "bolkhata-dusky.vercel.app", size=7, color=COLORS["muted"])
    c.label(62, 474, "Build for Bharat  /  Round 2", COLORS["mint"])
    c.text(62, 395, "BolKhata", size=54, color=COLORS["white"], bold=True)
    c.paragraph(64, 352, "A voice-first daily khata for street vendors and tiny shops.", width=46, size=21, color=(0.91, 0.96, 0.90), leading=29, bold=True)
    c.text(64, 260, "THEME", size=9, color=COLORS["mint"], bold=True)
    c.text(64, 240, "Livelihoods and small business", size=14, color=COLORS["white"], bold=True)
    c.text(64, 188, "ONE CORE FLOW", size=9, color=COLORS["mint"], bold=True)
    c.text(64, 164, "SPEAK  ->  READ BACK  ->  CONFIRM  ->  RECALL", size=15, color=COLORS["white"], bold=True)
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
        (58, "1. Speak", "Try: 'Rafiq ko 500 rupaye udhaar.' The prototype includes English, Hindi, Hinglish, and Marathi; BolKhata reads it back."),
        (274, "2. Review", "Hear and edit the type, customer, amount and reminder date. Nothing is saved until the seller confirms."),
        (490, "3. Confirm", "Save only after confirmation. BolKhata speaks a receipt, then updates the local balance and reminders."),
        (706, "4. Recall", "Ask by voice or text: 'Who still owes me money?' Hear or read a short ledger answer."),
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
    c.paragraph(80, 344, "Client: plain HTML, CSS, and JavaScript, served by Nginx in Docker.\n\nVoice: browser speech recognition and built-in speech synthesis when available; mic permission, language support, and network access can vary.\n\nData: browser localStorage for the prototype. No account, database, paid model, or secret key is needed to open the app.", width=58, size=11, color=COLORS["white"], leading=16)
    c.rect(588, 130, 314, 275, (0.15, 0.25, 0.20))
    c.label(610, 374, "If something fails", COLORS["mint"])
    c.paragraph(610, 344, "- Speech fails? Type an entry or question; answers stay visible.\n- Data cleared? Demo entries are lost; there is no sync or backup.\n- Misheard? Read back, edit, then confirm.\n- Transcription may use a browser service; use fictional data only.", width=34, size=11, color=COLORS["white"], leading=16)
    c.text(58, 86, "Scope boundary: not production bookkeeping, payment collection, or financial advice.", size=10, color=(0.77, 0.85, 0.79))
    c.footer(4, dark=True)
    slides.append(c)

    # Slide 5 - Stage-gated launch roadmap: phone first, optional soundbox later.
    c = new_light_slide("04  /  Proposed launch roadmap", "Phone-first launch; QR soundbox later", "Stage-gated plan only - no hardware, payment partner, or pilot is secured.")
    card(c, 58, 120, 264, 286, "Phase 0 / Validate", tint=COLORS["white"], accent=COLORS["gold"])
    c.paragraph(76, 347, "Talk with 5-10 Mumbai sellers about their udhaar workflow, languages, trust needs, and moments when entries get missed. Observe how they use a phone today.", width=33, size=10, color=COLORS["ink"], leading=14)
    c.label(76, 245, "Gate to build")
    c.paragraph(76, 225, "Document the top workflow and privacy needs; invite willing sellers to test. These conversations are planned, not completed.", width=33, size=10, color=COLORS["muted"], leading=14)

    card(c, 348, 120, 264, 286, "Phase 1 / Phone app", tint=COLORS["white"], accent=COLORS["green2"])
    c.paragraph(366, 347, "Build an Android-first app or installable PWA. Use the phone mic and speaker, typed fallback, editable review, and a local ledger. No new device to buy.", width=33, size=10, color=COLORS["ink"], leading=14)
    c.label(366, 245, "Small pilot")
    c.paragraph(366, 225, "Test with 5-10 sellers in one Mumbai market. Keep UPI payments outside the app at this stage; the current prototype does not process payments.", width=33, size=10, color=COLORS["muted"], leading=14)

    card(c, 638, 120, 264, 286, "Phase 2 / Optional device", tint=COLORS["white"], accent=COLORS["blue"])
    c.paragraph(656, 347, "After phone adoption, prototype an app-paired QR-speaker. The phone app can control it or run alone. Customers scan the merchant UPI QR; setup and pairing use a separate code.", width=33, size=10, color=COLORS["ink"], leading=14)
    c.label(656, 245, "Payment safety")
    c.paragraph(656, 225, "Announce a payment only from a verified provider confirmation, through a suitable partner. Otherwise, keep payment and udhaar records separate.", width=33, size=10, color=COLORS["muted"], leading=14)

    c.rect(58, 72, 844, 34, COLORS["palegold"])
    c.text(74, 85, "Build gates: repeat use + trusted records + willingness to pay before buying device inventory or expanding.", size=10, color=COLORS["ink"], bold=True)
    c.footer(5)
    slides.append(c)

    # Slide 6 - Go-to-market, revenue hypotheses, and measurable gates.
    c = new_light_slide("05  /  Business model and growth", "Earn trust; expand one market at a time", "Revenue, retention, and hardware economics are hypotheses to test - not established results.")
    card(c, 58, 132, 264, 278, "Reach sellers", tint=COLORS["white"], accent=COLORS["green2"])
    c.paragraph(76, 348, "Start with founder-led demos in one Mumbai market. Invite vendors through local market groups, associations, and seller referrals; onboard in the languages they use.", width=33, size=10, color=COLORS["ink"], leading=14)
    c.paragraph(76, 245, "Keep support practical: short setup, clear privacy, and an easy phone-only path. Early costs to test: app build, onboarding, support, and secure hosting. Delay hardware spend until demand is real.", width=33, size=10, color=COLORS["muted"], leading=14)

    card(c, 348, 132, 264, 278, "Revenue hypotheses", tint=COLORS["white"], accent=COLORS["gold"])
    c.paragraph(366, 348, "Test a free basic ledger against a low-cost subscription for optional backup, multi-device access, and reminders. No price is set until sellers show willingness to pay.", width=33, size=10, color=COLORS["ink"], leading=14)
    c.paragraph(366, 245, "If useful, test device sale or rental after reliability and repair costs are known. Payment income is not assumed; any later integration needs a qualified partner and review.", width=33, size=10, color=COLORS["muted"], leading=14)

    card(c, 638, 132, 264, 278, "Measure before scaling", tint=COLORS["white"], accent=COLORS["blue"])
    c.paragraph(656, 348, "Proposed targets: 8/10 test phrases with correct details on first pass; 4/5 sellers retrieve a balance unaided in under 30 seconds.", width=33, size=10, color=COLORS["ink"], leading=14)
    c.paragraph(656, 245, "Also track weekly repeat use, corrections, setup success, retention, and willingness to pay. If targets miss, fix the workflow and retest before hardware spend.", width=33, size=10, color=COLORS["muted"], leading=14)

    c.rect(58, 75, 844, 38, COLORS["pale"])
    c.paragraph(74, 99, "QR guardrail: payment QR and device-pairing QR are distinct; payment audio requires a verified partner event. BolKhata does not hold funds.", width=105, size=9, color=COLORS["ink"], leading=11, bold=True)
    c.footer(6)
    slides.append(c)

    return slides


def write_pdf(slides, out_path):
    objects = []
    objects.append(b"<< /Type /Catalog /Pages 2 0 R >>")
    page_ids = [5 + i * 2 for i in range(len(slides))]
    link_annotation_id = 5 + 2 * len(slides)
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
            f"/Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents {content_id} 0 R"
            + (f" /Annots [{link_annotation_id} 0 R]" if index == 0 else "")
            + " >>"
        ).encode("ascii")
        content = f"<< /Length {len(stream)} >>\nstream\n".encode("ascii") + stream + b"endstream"
        while len(objects) < page_id - 1:
            objects.append(b"<< >>")
        objects.append(page)
        objects.append(content)

    if len(objects) + 1 != link_annotation_id:
        raise ValueError("Unexpected PDF object numbering for the prototype link")
    objects.append(
        f"<< /Type /Annot /Subtype /Link /Rect [758 270 922 434] /Border [0 0 0] "
        f"/A << /S /URI /URI ({pdf_escape(QR_URL)}) >> >>".encode("ascii")
    )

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

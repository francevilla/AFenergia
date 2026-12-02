# -*- coding: utf-8 -*-
"""Genera il PDF executive del report AF Energia dal sorgente Markdown."""
import re
import sys
from fpdf import FPDF

SRC = sys.argv[1] if len(sys.argv) > 1 else "reports/AF-Energia_Report_Digitale_CEO.md"
OUT = sys.argv[2] if len(sys.argv) > 2 else SRC.replace(".md", ".pdf")
DOC_TITLE = sys.argv[3] if len(sys.argv) > 3 else "A.F. Energia — Report"
DOC_HEADER = sys.argv[4] if len(sys.argv) > 4 else "A.F. ENERGIA S.R.L.  ·  IL CANALE DIGITALE COME LEVA COMMERCIALE"
DOC_CLASS = sys.argv[5] if len(sys.argv) > 5 else "Riservato — uso interno"
COVER_CONTEXT = sys.argv[6] if len(sys.argv) > 6 else "Assessment digitale — Dicembre 2026"

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
NAVY = (20, 40, 70)
ACCENT = (0, 122, 94)      # verde energia
GRAY = (95, 105, 115)
LIGHT = (240, 243, 247)
DARK = (35, 40, 48)


class Report(FPDF):
    def __init__(self):
        super().__init__(format="A4")
        self.set_auto_page_break(True, margin=20)
        self.set_margins(20, 20, 20)
        self.add_font("dv", "", f"{FONT_DIR}/DejaVuSans.ttf")
        self.add_font("dv", "B", f"{FONT_DIR}/DejaVuSans-Bold.ttf")
        self.add_font("dvs", "", f"{FONT_DIR}/DejaVuSerif.ttf")
        self.add_font("dvs", "B", f"{FONT_DIR}/DejaVuSerif-Bold.ttf")
        self.cover = True

    # ---------- header / footer ----------
    def header(self):
        if self.cover:
            return
        self.set_font("dv", "B", 7.5)
        self.set_text_color(*GRAY)
        self.cell(0, 6, DOC_HEADER, align="L")
        self.set_draw_color(*ACCENT)
        self.set_line_width(0.4)
        self.line(20, 15, 190, 15)
        self.ln(12)

    def footer(self):
        self.set_y(-15)
        self.set_font("dv", "", 7.5)
        self.set_text_color(*GRAY)
        if self.cover:
            self.cell(0, 8, DOC_CLASS.upper(), align="C")
        else:
            self.cell(0, 8, f"{DOC_CLASS}     ·     Dicembre 2026     ·     Pagina {self.page_no()}/{{nb}}", align="C")

    # ---------- building blocks ----------
    def cover_page(self, title, subtitle, meta_lines):
        self.add_page()
        self.set_fill_color(*NAVY)
        self.rect(0, 0, 210, 297, style="F")
        # accent bar
        self.set_fill_color(*ACCENT)
        self.rect(20, 52, 38, 3, style="F")
        self.set_xy(20, 62)
        self.set_font("dv", "B", 13)
        self.set_text_color(255, 255, 255)
        self.cell(0, 8, "A.F. ENERGIA S.R.L.", ln=1)
        self.set_font("dv", "", 9)
        self.set_text_color(190, 205, 220)
        self.cell(0, 6, COVER_CONTEXT, ln=1)

        self.set_xy(20, 108)
        self.set_font("dvs", "B", 26)
        self.set_text_color(255, 255, 255)
        cover_title = subtitle if subtitle else "Report"
        self.multi_cell(170, 12, cover_title, align="L")

        self.set_x(20)
        self.set_font("dv", "", 11)
        self.set_text_color(205, 218, 230)
        self.multi_cell(165, 6.5, "A.F. Energia S.r.l. — documento riservato", align="L")

        # bottom meta block
        self.set_xy(20, 236)
        self.set_draw_color(90, 115, 145)
        self.set_line_width(0.3)
        self.line(20, 232, 190, 232)
        self.set_font("dv", "", 8.5)
        self.set_text_color(190, 205, 220)
        for line in meta_lines:
            self.cell(0, 6, line, ln=1)
        self.cover = False

    def _keep_next(self, needed):
        if self.get_y() + needed > self.h - 22:
            self.add_page()

    def _page_bottom(self):
        return self.h - 22

    def h1(self, text):
        self._keep_next(55)
        self.ln(4)
        self.set_font("dv", "B", 15)
        self.set_text_color(*NAVY)
        self.multi_cell(0, 7.5, text, align="L")
        self.set_draw_color(*ACCENT)
        self.set_line_width(0.6)
        y = self.get_y() + 1
        self.line(20, y, 52, y)
        self.ln(6)

    def h2(self, text, needed=45):
        self._keep_next(needed)
        self.ln(3)
        self.set_font("dv", "B", 11.5)
        self.set_text_color(*NAVY)
        self.multi_cell(0, 6.5, text, align="L")
        self.ln(2.5)

    def h3(self, text):
        self._keep_next(35)
        self.ln(2)
        self.set_font("dv", "B", 10)
        self.set_text_color(*ACCENT)
        self.multi_cell(0, 6, text, align="L")
        self.ln(1.5)

    def para(self, text, size=9.5, color=DARK, style="", lh=5.4):
        self.set_font("dv", style, size)
        self.set_text_color(*color)
        lines = self.multi_cell(0, lh, text, dry_run=True, output="LINES", align="L")
        # Evita vedove/orfane: un paragrafo breve passa intero alla pagina successiva.
        if len(lines) <= 10 and self.get_y() + len(lines) * lh + 2.6 > self._page_bottom():
            self.add_page()
        self.multi_cell(0, lh, text, align="L")
        self.ln(2.6)

    def bullet(self, text, size=9.5, marker="•"):
        self.set_font("dv", "", size)
        self.set_text_color(*DARK)
        x = self.get_x()
        self.set_text_color(*ACCENT)
        self.set_font("dv", "B", size)
        self.cell(6, 5.4, marker)
        self.set_font("dv", "", size)
        self.set_text_color(*DARK)
        self.multi_cell(0, 5.4, text, align="L")
        self.set_x(x)
        self.ln(1.2)

    def quote_box(self, text):
        self.ln(1)
        self.set_fill_color(*LIGHT)
        self.set_draw_color(*ACCENT)
        self.set_line_width(0.8)
        y0 = self.get_y()
        self.set_x(22)
        self.set_font("dv", "B", 10)
        self.set_text_color(*NAVY)
        self.multi_cell(166, 6, text, fill=True, border=0, align="L")
        y1 = self.get_y()
        self.line(20, y0, 20, y1)
        self.ln(4)

    def _table_header(self, headers, widths, font_size, line_h=5.0):
        self.set_font("dv", "B", font_size)
        # calcola altezza necessaria per header multi-riga
        heights = []
        for w, h in zip(widths, headers):
            n = self.multi_cell(w, line_h, str(h), dry_run=True, output="LINES", align="L")
            heights.append(len(n))
        head_h = max(heights) * line_h + 3
        y0 = self.get_y()
        x0 = self.get_x()
        self.set_fill_color(*NAVY)
        self.rect(x0, y0, sum(widths), head_h, style="F")
        self.set_text_color(255, 255, 255)
        for i, (w, h) in enumerate(zip(widths, headers)):
            self.set_xy(x0 + sum(widths[:i]), y0 + 1.5)
            self.multi_cell(w, line_h, str(h), align="L")
        self.set_xy(x0, y0 + head_h)
        return head_h

    def table(self, headers, rows, widths, font_size=8.3):
        line_h = 5.0

        def header_height():
            heights = []
            for w, h in zip(widths, headers):
                self.set_font("dv", "B", font_size)
                n = self.multi_cell(w, line_h, str(h), dry_run=True, output="LINES", align="L")
                heights.append(len(n))
            return max(heights) * line_h + 3

        # Se la tabella contiene una riga lunga, non isolarne due spezzoni su due pagine.
        row_heights = []
        for row in rows:
            heights = []
            for w, txt in zip(widths, row):
                self.set_font("dv", "", font_size)
                n = self.multi_cell(w, line_h, str(txt), dry_run=True, output="LINES", align="L")
                heights.append(len(n))
            row_heights.append(max(heights) * line_h + 2.5)
        table_height = header_height() + sum(row_heights) + 5
        if table_height <= 190 and self.get_y() + table_height > self._page_bottom():
            self.add_page()

        self._table_header(headers, widths, font_size, line_h)
        self.set_font("dv", "", font_size)
        self.set_text_color(*DARK)
        fill = False
        for row, row_h in zip(rows, row_heights):
            if self.get_y() + row_h > self._page_bottom():
                self.add_page()
                self._table_header(headers, widths, font_size, line_h)
                self.set_font("dv", "", font_size)
                self.set_text_color(*DARK)
                fill = False
            y_start = self.get_y()
            x_start = self.get_x()
            if fill:
                self.set_fill_color(*LIGHT)
                self.rect(x_start, y_start, sum(widths), row_h, style="F")
            for i, (w, txt) in enumerate(zip(widths, row)):
                self.set_xy(x_start + sum(widths[:i]), y_start + 1.2)
                self.set_font("dv", "B" if i == 0 else "", font_size)
                self.multi_cell(w, line_h, str(txt), align="L")
            self.set_xy(x_start, y_start + row_h)
            self.set_draw_color(220, 225, 230)
            self.set_line_width(0.2)
            self.line(x_start, self.get_y(), x_start + sum(widths), self.get_y())
            fill = not fill
        self.ln(5)


def parse_md(path):
    """Parser minimale: headings, paragrafi, bullet, quote, tabelle, hr."""
    blocks = []
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1
            continue
        if line.strip() == "---":
            blocks.append(("hr", None))
            i += 1
            continue
        m = re.match(r"^(#{1,3})\s+(.*)$", line)
        if m:
            blocks.append((f"h{len(m.group(1))}", m.group(2).strip()))
            i += 1
            continue
        if line.startswith("> "):
            blocks.append(("quote", line[2:].strip()))
            i += 1
            continue
        if re.match(r"^\d+\.\s+", line):
            blocks.append(("num", line.strip()))
            i += 1
            continue
        if line.startswith("- "):
            blocks.append(("bullet", line[2:].strip()))
            i += 1
            continue
        if line.startswith("|"):
            tbl = []
            while i < len(lines) and lines[i].startswith("|"):
                tbl.append(lines[i])
                i += 1
            rows = []
            for t in tbl:
                cells = [c.strip() for c in t.strip().strip("|").split("|")]
                if all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    continue
                rows.append(cells)
            blocks.append(("table", rows))
            continue
        # paragraph (join continuation lines)
        para = [line]
        while i + 1 < len(lines) and lines[i + 1].strip() and not re.match(r"^(#{1,3}\s|>\s|-\s|\d+\.\s|\||---)", lines[i + 1]):
            i += 1
            para.append(lines[i].rstrip())
        blocks.append(("p", " ".join(para)))
        i += 1
    return blocks


def strip_md(text):
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"\*(.+?)\*", r"\1", text)
    text = re.sub(r"`(.+?)`", r"\1", text)
    text = text.replace("  ", " ")
    return text


def main():
    blocks = parse_md(SRC)
    pdf = Report()
    pdf.alias_nb_pages()
    pdf.set_title(DOC_TITLE)
    pdf.set_author("Assessment AF Energia — Dicembre 2026")
    pdf.set_subject(DOC_TITLE)
    pdf.set_keywords(f"AF Energia, {DOC_TITLE}, assessment preliminare, Dicembre 2026")

    # Deriva sottotitolo e metadati dalle righe grezze (i metadati sono una riga per campo)
    subtitle = ""
    for kind, payload in blocks[:6]:
        if kind == "h2":
            subtitle = strip_md(payload)
            break
    meta = []
    with open(SRC, encoding="utf-8") as f:
        raw_lines = f.read().splitlines()
    for line in raw_lines[:15]:
        m = re.match(r"\*\*(Destinatario|Perimetro|Data|Redatto da):\*\*\s*(.*)", line)
        if m:
            meta.append(f"{m.group(1)}: {strip_md(m.group(2))}")
    if not meta:
        meta = ["Dicembre 2026"]
    pdf.cover_page("A.F. Energia S.r.l.", subtitle, meta)
    # Chiudi la copertina (footer emesso con cover=True) e riparti dal contenuto
    pdf.cover = False
    pdf.add_page()

    # Skip cover headings already used (first h1, h2, h3, hr)
    num_counter = [0]
    appendix = [False]
    skip = 4
    for bi, (kind, payload) in enumerate(blocks):
        if skip > 0:
            if kind in ("h1", "h2", "h3", "hr"):
                skip -= 1
                continue
        if kind == "p" and re.match(r"\*\*(Destinatario|Perimetro|Classificazione|Redatto da|Data|Riferimenti):", payload):
            continue
        if kind == "hr":
            num_counter[0] = 0
            pdf.ln(2)
            continue
        if kind == "h1":
            pdf.h1(strip_md(payload))
        elif kind == "h2":
            if strip_md(payload).startswith("Appendice"):
                pdf.add_page()
                appendix[0] = True
            next_is_table = bi + 1 < len(blocks) and blocks[bi + 1][0] == "table"
            pdf.h2(strip_md(payload), needed=230 if next_is_table else 45)
        elif kind == "h3":
            pdf.h3(strip_md(payload))
        elif kind == "p":
            txt = strip_md(payload)
            if appendix[0]:
                pdf.para(txt, size=8.3, color=GRAY, lh=4.8)
            elif txt.startswith("Nota metodologica:"):
                pdf.para(txt, size=8.3, color=GRAY, lh=4.8)
            else:
                pdf.para(txt)
        elif kind == "quote":
            pdf.quote_box(strip_md(payload))
        elif kind == "bullet":
            if appendix[0]:
                pdf.bullet(strip_md(payload), size=8.3)
            else:
                pdf.bullet(strip_md(payload))
        elif kind == "num":
            mnum = re.match(r"^(\d+)\.\s*(.*)$", payload, re.S)
            if mnum:
                num_counter[0] = int(mnum.group(1))
                num_text = mnum.group(2)
            else:
                num_counter[0] += 1
                num_text = payload
            pdf.bullet(strip_md(num_text), marker=f"{num_counter[0]}.")
        elif kind == "table":
            rows = payload
            headers = rows[0]
            body = rows[1:]
            ncol = len(headers)
            if ncol == 2:
                widths = [52, 118]
            elif ncol == 3:
                widths = [58, 58, 54]
            elif ncol == 4:
                widths = [45, 45, 45, 35]
            elif ncol == 5:
                widths = [8, 66, 28, 44, 24]
            else:
                widths = [170 // ncol] * ncol
            body = [[strip_md(c) for c in r] for r in body]
            headers = [strip_md(h) for h in headers]
            pdf.table(headers, body, widths)

    pdf.output(OUT)
    print("written", OUT)


if __name__ == "__main__":
    main()
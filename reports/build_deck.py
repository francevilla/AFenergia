# -*- coding: utf-8 -*-
"""Pitch deck 16:9 per AF Energia — proposta Deep CMS.

Genera un PDF in formato presentazione con diagrammi vettoriali.
"""
from fpdf import FPDF

OUT = "reports/AF-Energia_Pitch_DeepCMS.pdf"
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

NAVY = (20, 40, 70)
NAVY_DARK = (13, 27, 48)
ACCENT = (0, 150, 110)
ACCENT_SOFT = (225, 243, 237)
GRAY = (100, 110, 122)
MID = (150, 160, 172)
LIGHT = (243, 246, 249)
DARK = (35, 42, 52)
WHITE = (255, 255, 255)
AMBER = (196, 128, 20)
RED = (176, 60, 55)

W, H = 338.7, 190.5  # 16:9 in mm (13.333 x 7.5 in)


class Deck(FPDF):
    def __init__(self):
        super().__init__(orientation="L", format=(H, W), unit="mm")
        self.set_auto_page_break(False)
        self.set_margins(0, 0, 0)
        self.add_font("dv", "", f"{FONT_DIR}/DejaVuSans.ttf")
        self.add_font("dv", "B", f"{FONT_DIR}/DejaVuSans-Bold.ttf")
        self.add_font("dvs", "", f"{FONT_DIR}/DejaVuSerif.ttf")
        self.add_font("dvs", "B", f"{FONT_DIR}/DejaVuSerif-Bold.ttf")
        self.page_no_total = 18

    # ---------- primitives ----------
    def bg(self, color):
        self.set_fill_color(*color)
        self.rect(0, 0, W, H, style="F")

    def txt(self, x, y, txt, size=11, color=DARK, style="", w=0, h=6, align="L"):
        self.set_xy(x, y)
        self.set_font("dv", style, size)
        self.set_text_color(*color)
        if w:
            self.multi_cell(w, h, txt, align=align)
        else:
            self.cell(0, h, txt, align=align)

    def heading(self, txt, kicker=None, dark=False):
        if kicker:
            self.txt(18, 13, kicker.upper(), size=8.5, color=ACCENT if not dark else (140, 220, 190), style="B")
        self.txt(18, 19, txt, size=22, color=WHITE if dark else NAVY, style="B", w=W - 36, h=10)
        self.set_draw_color(*(ACCENT if not dark else (90, 200, 160)))
        self.set_line_width(0.8)
        self.line(18, 33, 52, 33)

    def draw_footer(self, n, dark=False):
        self.set_draw_color(*(60, 80, 105) if dark else (220, 226, 232))
        self.set_line_width(0.2)
        self.line(18, H - 12, W - 18, H - 12)
        self.set_font("dv", "", 7)
        self.set_text_color(*(150, 170, 195) if dark else GRAY)
        self.set_xy(18, H - 10)
        self.cell(0, 5, "A.F. ENERGIA S.R.L.  ·  VALUTAZIONE MIGRAZIONE A DEEP CMS  ·  RISERVATO")
        self.set_xy(W - 40, H - 10)
        self.cell(0, 5, f"{n} / {self.page_no_total}", align="R")

    def card(self, x, y, w, h, title, body, accent=ACCENT, title_size=11, body_size=9):
        self.set_fill_color(*WHITE)
        self.set_draw_color(225, 230, 236)
        self.set_line_width(0.25)
        self.rect(x, y, w, h, style="DF")
        self.set_fill_color(*accent)
        self.rect(x, y, 2.2, h, style="F")
        self.txt(x + 7, y + 7, title, size=title_size, color=NAVY, style="B", w=w - 12, h=6)
        self.txt(x + 7, y + 17, body, size=body_size, color=DARK, w=w - 12, h=5.1)

    def pill(self, x, y, txt, color=ACCENT, w=None):
        self.set_font("dv", "B", 8)
        tw = self.get_string_width(txt) + 8 if w is None else w
        self.set_fill_color(*color)
        self.rect(x, y, tw, 7, style="F")
        self.set_xy(x, y + 0.6)
        self.set_text_color(*WHITE)
        self.cell(tw, 5.5, txt, align="C")
        return tw

    def bullet_list(self, x, y, items, width, size=10, gap=7.5, color=DARK, bullet_color=ACCENT):
        for i, item in enumerate(items):
            yy = y + i * gap
            self.set_fill_color(*bullet_color)
            self.rect(x, yy + 1.8, 2.2, 2.2, style="F")
            self.txt(x + 6, yy, item, size=size, color=color, w=width - 6, h=5.6)

    def table(self, x, y, widths, headers, rows, font_size=8.2, row_h=None, header_h=8, aligns=None):
        aligns = aligns or ["L"] * len(widths)
        total = sum(widths)
        # header
        self.set_fill_color(*NAVY)
        self.rect(x, y, total, header_h, style="F")
        self.set_font("dv", "B", font_size)
        self.set_text_color(*WHITE)
        cx = x
        for w, h, a in zip(widths, headers, aligns):
            self.set_xy(cx + 2, y + 1.6)
            self.cell(w - 4, 5, h, align=a)
            cx += w
        # rows
        cy = y + header_h
        for ri, row in enumerate(rows):
            # dynamic height
            lines = 1
            for w, txt in zip(widths, row):
                self.set_font("dv", "", font_size)
                n = len(self.multi_cell(w - 4, 4.8, str(txt), dry_run=True, output="LINES"))
                lines = max(lines, n)
            rh = row_h or (lines * 4.8 + 3.2)
            if ri % 2 == 0:
                self.set_fill_color(*LIGHT)
                self.rect(x, cy, total, rh, style="F")
            self.set_draw_color(225, 230, 236)
            self.set_line_width(0.15)
            self.line(x, cy + rh, x + total, cy + rh)
            cx = x
            for ci, (w, txt, a) in enumerate(zip(widths, row, aligns)):
                self.set_xy(cx + 2, cy + 1.6)
                self.set_font("dv", "B" if ci == 0 else "", font_size)
                self.set_text_color(*NAVY if ci == 0 else DARK)
                self.multi_cell(w - 4, 4.8, str(txt), align=a)
                cx += w
            cy += rh
        return cy

    def arrow(self, x1, y1, x2, y2, color=ACCENT, width=1.0, head=2.5):
        self.set_draw_color(*color)
        self.set_line_width(width)
        self.line(x1, y1, x2, y2)
        # arrow head
        import math
        ang = math.atan2(y2 - y1, x2 - x1)
        a1 = ang + math.radians(155)
        a2 = ang - math.radians(155)
        self.set_fill_color(*color)
        p1 = (x2, y2)
        p2 = (x2 + head * math.cos(a1), y2 + head * math.sin(a1))
        p3 = (x2 + head * math.cos(a2), y2 + head * math.sin(a2))
        # triangle via polygon
        self.polygon([p1, p2, p3], style="F")

    def box(self, x, y, w, h, title, lines, fill=WHITE, border=ACCENT, title_color=NAVY, body_color=DARK, title_size=10, body_size=8.2):
        self.set_fill_color(*fill)
        self.set_draw_color(*border)
        self.set_line_width(0.4)
        self.rect(x, y, w, h, style="DF")
        self.txt(x + 4, y + 4, title, size=title_size, color=title_color, style="B", w=w - 8, h=5.5)
        yy = y + 12
        for line in lines:
            self.txt(x + 4, yy, line, size=body_size, color=body_color, w=w - 8, h=4.5)
            yy += 5.2


# ----------------------------- slides -----------------------------
def build():
    d = Deck()
    total = 18
    d.page_no_total = total

    # 1 — cover
    d.add_page()
    d.bg(NAVY_DARK)
    d.set_fill_color(*ACCENT)
    d.rect(18, 26, 42, 3, style="F")
    d.txt(18, 36, "A.F. ENERGIA S.R.L.", size=13, color=WHITE, style="B")
    d.txt(18, 46, "Valutazione tecnica · Dicembre 2026", size=9.5, color=(180, 200, 220))
    d.set_font("dvs", "B", 30)
    d.set_text_color(*WHITE)
    d.set_xy(18, 66)
    d.multi_cell(280, 14, "Dal sito vetrina alla\npiattaforma commerciale digitale", align="L")
    d.txt(18, 108, "Valutazione di fattibilità: migrazione da WordPress a Deep CMS", size=13, color=(205, 220, 235), w=290, h=7)
    d.txt(18, 120, "con il piano per l'attivazione online dei contratti", size=11, color=(160, 190, 215), w=290, h=7)
    d.set_draw_color(80, 105, 140)
    d.set_line_width(0.3)
    d.line(18, 150, W - 18, 150)
    d.txt(18, 155, "Destinatario: Direzione Generale / Direzione IT", size=9, color=(185, 205, 225))
    d.txt(18, 162, "Redatto da: [Proponente]  ·  Base: assessment tecnico del 2/12/2026", size=9, color=(185, 205, 225))
    d.txt(18, H - 12, "RISERVATO", size=7.5, color=(150, 175, 200), style="B")

    # 2 — agenda
    d.add_page(); d.bg(WHITE); d.heading("Cosa vedremo", "Agenda")
    items = [
        ("01", "Il punto di partenza", "Le criticità misurate sull'attuale sito WordPress"),
        ("02", "I requisiti", "Cosa deve garantire la nuova piattaforma"),
        ("03", "La valutazione", "Deep CMS: copertura, limiti, alternative"),
        ("04", "Il progetto", "Architettura, attivazione online, roadmap"),
        ("05", "La decisione", "Investimento, rischi, prossimi passi"),
    ]
    y = 48
    for num, t, b in items:
        d.set_fill_color(*LIGHT)
        d.rect(18, y, W - 36, 20, style="F")
        d.txt(24, y + 4, num, size=15, color=ACCENT, style="B")
        d.txt(46, y + 3, t, size=12, color=NAVY, style="B")
        d.txt(46, y + 11, b, size=9, color=GRAY)
        y += 24
    d.draw_footer(2)

    # 3 — executive summary
    d.add_page(); d.bg(WHITE); d.heading("Tre messaggi per la Direzione", "Executive summary")
    d.card(18, 46, 98, 92, "1 · Il problema",
           "Il sito attuale non consente di sottoscrivere un contratto online: ogni vendita passa da un modulo, una telefonata e una firma cartacea. È il principale limite commerciale del canale digitale.",
           body_size=9.2)
    d.card(124, 46, 98, 92, "2 · La valutazione",
           "Deep CMS copre nativamente 8 requisiti tecnici su 10 (sicurezza, SEO, consensi, performance, autonomia). Non risolve da solo il portale bollette né l'attivazione contratti: quello è un progetto custom, come su ogni piattaforma.",
           body_size=9.2)
    d.card(230, 46, 90, 92, "3 · La proposta",
           "Migrare il sito istituzionale con un piano SEO-safe e avviare in parallelo la discovery del modulo di attivazione online. Decisione richiesta: via libera alla fase 0 e mandato per la discovery.",
           body_size=9.2)
    d.set_fill_color(*ACCENT_SOFT)
    d.rect(18, 146, W - 36, 24, style="F")
    d.txt(24, 151, "Principio guida", size=9, color=ACCENT, style="B")
    d.txt(24, 158, "Non un restyling: una riduzione del rischio tecnico e l'apertura di un canale di vendita che oggi non esiste.", size=11, color=NAVY, style="B", w=W - 48, h=6)
    d.draw_footer(3)

    # 4 — current stack
    d.add_page(); d.bg(WHITE); d.heading("Il punto di partenza: uno stack frammentato", "Assessment tecnico")
    # left: stack
    d.txt(18, 44, "Stack rilevato", size=11, color=NAVY, style="B")
    d.table(18, 52, [58, 95], ["Componente", "Tecnologia"], [
        ["CMS", "WordPress + tema custom"],
        ["SEO", "Yoast (sitemap, robots)"],
        ["Privacy", "Complianz / TCF"],
        ["Moduli", "8+ varianti duplicate nel tema"],
        ["Portale clienti", "ASP.NET WebForms, link HTTP"],
    ], font_size=8.5)
    # right: findings
    d.txt(188, 44, "Evidenze chiave", size=11, color=NAVY, style="B")
    d.bullet_list(188, 52, [
        "Nessuna sottoscrizione online",
        "Prezzi solo in PDF scaricabili",
        "Popup e contenuti 2020-2021 ancora in home",
        "llms.txt assente; schema Offer/FAQ da completare",
        "Portale clienti legacy e link in chiaro",
    ], width=132, size=9.5, gap=10)
    d.draw_footer(4)

    # 5 — funnel
    d.add_page(); d.bg(WHITE); d.heading("Il funnel attuale si interrompe prima del contratto", "Criticità di business")
    steps = [
        ("Scopri\nl'offerta", ACCENT), ("Valuta il prezzo\n(solo PDF)", AMBER),
        ("Richiedi\npreventivo", AMBER), ("Attesa\nrichiamata", AMBER),
        ("Firma\ncartacea/PEC", RED), ("Attivazione\nmanuale", RED),
    ]
    x = 18
    widths = [44, 48, 46, 42, 46, 46]
    gap = 8
    for i, ((label, col), w) in enumerate(zip(steps, widths)):
        d.set_fill_color(*col)
        d.rect(x, 66, w, 26, style="F")
        d.set_xy(x, 70)
        d.set_font("dv", "B", 9)
        d.set_text_color(*WHITE)
        d.multi_cell(w, 5.5, label, align="C")
        if i < len(steps) - 1:
            d.arrow(x + w + 1, 79, x + w + gap - 1, 79, color=MID, width=0.8, head=2)
        x += w + gap
    d.txt(18, 104, "Conseguenze", size=11, color=NAVY, style="B")
    d.bullet_list(18, 112, [
        "I clienti " + "“pronti adesso”" + " non possono concludere: vanno dai competitor che attivano online.",
        "Il commerciale ricostruisce i consumi da bollette cartacee: data-entry a basso valore.",
        "Su mobile la frizione è massima: upload file, moduli lunghi, nessuna alternativa rapida.",
    ], width=300, size=9.5, gap=8.5)
    d.draw_footer(5)

    # 6 — status quo cost
    d.add_page(); d.bg(WHITE); d.heading("Il costo dello status quo", "Perché cambiare")
    d.card(18, 48, 98, 84, "Manutenzione",
           "Core, tema e plugin da aggiornare e verificare. Nel 2025 il 91% delle 11.334 nuove vulnerabilità WordPress era nei plugin (Patchstack, citato nella fonte).")
    d.card(124, 48, 98, 84, "Rigidità",
           "Ogni nuova offerta o landing richiede intervento tecnico: il marketing non è autonomo e i prezzi restano confinati nei PDF.")
    d.card(230, 48, 90, 84, "Rischio",
           "Portale clienti legacy e link HTTP: warning dei browser, esposizione di credenziali e bollette, percezione di scarsa sicurezza.")
    d.txt(18, 144, "Il punto non è “WordPress è vecchio”: è che il modello a plugin non è presidiabile senza un costo tecnico continuativo.", size=10.5, color=NAVY, style="B", w=W - 36, h=6)
    d.draw_footer(6)

    # 7 — requirements
    d.add_page(); d.bg(WHITE); d.heading("Dieci requisiti per la nuova piattaforma", "Dall'assessment ai requisiti")
    rows = [
        ["R1", "HTTPS e header di sicurezza", "R6", "llms.txt + JSON-LD nativi"],
        ["R2", "Niente plugin di terzi", "R7", "HTML SSR, WebP, CDN"],
        ["R3", "Prezzi come contenuti strutturati", "R8", "Autonomia editoriale e revisioni"],
        ["R4", "Un solo modulo parametrico", "R9", "Attivazione contratto online"],
        ["R5", "URL, sitemap, hreflang coerenti", "R10", "Redirect 301 in migrazione"],
    ]
    d.table(18, 48, [14, 137, 14, 137], ["#", "Requisito", "#", "Requisito"], rows, font_size=9)
    d.set_fill_color(*ACCENT_SOFT)
    d.rect(18, 140, W - 36, 24, style="F")
    d.txt(24, 145, "Legenda", size=8.5, color=ACCENT, style="B")
    d.txt(24, 152, "R1–R8: piattaforma/configurazione  ·  R10: progetto di migrazione  ·  R9: sviluppo custom (il vero progetto)", size=10, color=NAVY, style="B", w=W - 48, h=5.5)
    d.draw_footer(7)

    # 8 — what Deep CMS is
    d.add_page(); d.bg(WHITE); d.heading("Deep CMS: cosa è, in fatti verificabili", "La piattaforma valutata")
    d.txt(18, 44, "Dalla documentazione pubblica del fornitore (consultata il 2/12/2026)", size=9, color=GRAY)
    d.bullet_list(18, 54, [
        "CMS gestito da Deep Marketing (Italia); non esegue PHP, non usa plugin WordPress",
        "Editor visuale, blog, collezioni con campi personalizzati, moduli con archivio",
        "Cookie bar + registro consensi con ricevute e versione dell'informativa",
        "Statistiche senza cookie; area riservata via link personale; multilingua/hreflang",
        "JSON-LD, sitemap e llms.txt nativi; controllo titolo/descrizione pre-pubblicazione",
        "Cloudflare, WebP responsive, HTML server-rendered, header HSTS/CSP, Turnstile",
        "Bozze, revisioni, permessi e accesso MCP per aggiornamenti via AI con registro",
    ], width=300, size=9.4, gap=9)
    d.set_fill_color(*LIGHT)
    d.rect(18, 150, W - 36, 20, style="F")
    d.txt(24, 155, "Prezzi pubblici (IVA esclusa): 49 €/mese · Pro da 1.500 € una tantum + 150 €/mese · extra a preventivo", size=10, color=NAVY, style="B", w=W - 48, h=6)
    d.draw_footer(8)

    # 9 — coverage map
    d.add_page(); d.bg(WHITE); d.heading("Copertura dei requisiti: cosa è nativo, cosa no", "Valutazione")
    rows = [
        ["R1–R2", "Sicurezza + no plugin", "Piattaforma", "Nativa"],
        ["R3–R4", "Prezzi strutturati + modulo unico", "Configurazione", "Nativa"],
        ["R5–R6", "URL/sitemap + llms.txt/JSON-LD", "Piattaforma", "Nativa"],
        ["R7", "Performance", "Piattaforma", "Da misurare su AF"],
        ["R8", "Autonomia editoriale", "Piattaforma", "Nativa"],
        ["R10", "Redirect 301", "Migrazione", "Progetto"],
        ["R9", "Attivazione online", "Sviluppo custom", "Extra a preventivo"],
    ]
    d.table(18, 48, [20, 106, 80, 96], ["Req.", "Ambito", "Tipo", "Copertura"], rows, font_size=8.8)
    d.draw_footer(9)

    # 10 — limits
    d.add_page(); d.bg(WHITE); d.heading("Cosa Deep CMS non risolve", "Limiti dichiarati")
    limits = [
        ("Portale bollette/consumi", "Non è un CMS: resta un sistema a sé. HTTPS/HSTS subito; eventuale sostituzione come progetto software distinto."),
        ("Attivazione contratti", "Non esiste out-of-the-box: POD/PDR, firma OTP/FEQ e integrazione CRM/ERP sono sviluppo custom."),
        ("Migrazione dei contenuti", "L'export WordPress (WXR) porta i contenuti, non tema e funzioni: pagine e moduli vanno ricostruiti."),
        ("Dipendenza dal fornitore", "Da verificare in contratto: export dati, portabilità dominio, SLA, recesso, titolarità dei dati."),
        ("Benchmark", "I punteggi del fornitore non sono i nostri: misurare su staging AF prima del go-live."),
        ("Costi extra", "Il listino copre il sito; attivazione, e-commerce e altri moduli sono a preventivo."),
    ]
    y = 46
    for i, (t, b) in enumerate(limits):
        col = i % 2
        row = i // 2
        d.card(18 + col * 158, y + row * 34, 148, 29, t, b, accent=AMBER if i < 3 else GRAY, title_size=9.5, body_size=7.8)
    d.draw_footer(10)

    # 11 — architecture diagram
    d.add_page(); d.bg(WHITE); d.heading("Architettura target", "Il disegno")
    # central CMS
    d.box(120, 62, 98, 52, "Deep CMS", [
        "Sito + offerte + news",
        "Moduli lead / preventivo",
        "Area riservata documenti",
        "SEO · consensi · analytics",
    ], fill=ACCENT_SOFT, border=ACCENT, title_size=12, body_size=8.5)
    # left inputs
    d.box(18, 56, 76, 26, "Marketing", ["Editor visuale", "Bozze e revisioni"], title_size=9.5, body_size=8)
    d.box(18, 92, 76, 26, "AI / MCP", ["Aggiornamenti con permessi", "Registro modifiche"], title_size=9.5, body_size=8)
    d.arrow(94, 69, 120, 79, color=ACCENT)
    d.arrow(94, 105, 120, 95, color=ACCENT)
    # right outputs
    d.box(244, 46, 76, 26, "Clienti", ["Sito, offerte, prezzi", "Area documenti"], title_size=9.5, body_size=8)
    d.box(244, 80, 76, 26, "Moduli lead", ["Routing commerciale", "SLA richiamata"], title_size=9.5, body_size=8)
    d.box(244, 114, 76, 26, "Attivazione online", ["Modulo custom + firma", "→ CRM / back office"], title_size=9.5, body_size=8, border=AMBER)
    d.arrow(218, 76, 244, 62, color=ACCENT)
    d.arrow(218, 88, 244, 93, color=ACCENT)
    d.arrow(218, 102, 244, 126, color=AMBER)
    # bottom legacy
    d.box(120, 136, 98, 26, "Portale clienti (fuori CMS)", ["HTTPS/HSTS subito · sostituzione come progetto a sé"], fill=LIGHT, border=GRAY, title_size=9.5, body_size=8)
    d.arrow(169, 114, 169, 136, color=GRAY)
    d.draw_footer(11)

    # 12 — activation flow
    d.add_page(); d.bg(WHITE); d.heading("Il progetto che cambia il business: attivazione online", "R9 · sviluppo custom")
    steps = [
        ("1", "Offerta\ncon prezzo"), ("2", "CAP e\nPOD/PDR"),
        ("3", "Anagrafica\n+ documento"), ("4", "Riepilogo\ncondizioni"),
        ("5", "Firma\nOTP/FEQ"), ("6", "Back office\n+ CRM"),
    ]
    x = 18
    for i, (n, label) in enumerate(steps):
        w = 46
        d.set_fill_color(*ACCENT)
        d.circle(x + w / 2, 62, 6, style="F")
        d.set_xy(x + w / 2 - 6, 59)
        d.set_font("dv", "B", 10)
        d.set_text_color(*WHITE)
        d.cell(12, 6, n, align="C")
        d.set_xy(x, 74)
        d.set_font("dv", "B", 9)
        d.set_text_color(*NAVY)
        d.multi_cell(w, 5, label, align="C")
        if i < len(steps) - 1:
            d.arrow(x + w - 2, 62, x + w + 8, 62, color=MID, width=0.8, head=2)
        x += w + 10
    d.txt(18, 104, "Da progettare con IT e Compliance", size=11, color=NAVY, style="B")
    d.bullet_list(18, 112, [
        "Validazioni POD/PDR, upload documentale, gestione degli errori e degli stati pratica",
        "Provider di firma e conservazione documentale conforme ai requisiti ARERA/GDPR",
        "Integrazione con CRM/ERP e instradamento al commerciale con SLA dichiarato",
        "Tracciamento del funnel per step e dispositivo: la base per ottimizzare su dati reali",
    ], width=300, size=9.3, gap=8)
    d.draw_footer(12)

    # 13 — roadmap
    d.add_page(); d.bg(WHITE); d.heading("Roadmap: 12 settimane + evoluzione", "Piano di lavoro")
    phases = [
        ("0", "Discovery", "1–2 sett.", "Inventario, mappa URL, baseline"),
        ("1", "Setup + design", "2–3 sett.", "Staging navigabile"),
        ("2", "Contenuti", "2–3 sett.", "Parità + miglioramenti"),
        ("3", "Compliance/QA", "1–2 sett.", "Checklist qualità"),
        ("4", "Go-live", "1 sett.", "Redirect 301 + Search Console"),
    ]
    x = 18
    for i, (n, t, dur, out) in enumerate(phases):
        w = 56
        d.set_fill_color(*NAVY)
        d.rect(x, 54, w, 9, style="F")
        d.set_xy(x, 55.5)
        d.set_font("dv", "B", 9)
        d.set_text_color(*WHITE)
        d.cell(w, 5, f"Fase {n} · {dur}", align="C")
        d.set_fill_color(*LIGHT)
        d.rect(x, 63, w, 34, style="F")
        d.txt(x + 4, 68, t, size=11, color=NAVY, style="B", w=w - 8, h=5.5)
        d.txt(x + 4, 77, out, size=8, color=DARK, w=w - 8, h=4.8)
        if i < len(phases) - 1:
            d.arrow(x + w + 1, 67, x + w + 7, 67, color=MID, width=0.8, head=2)
        x += w + 9
    d.set_fill_color(*ACCENT_SOFT)
    d.rect(18, 110, W - 36, 26, style="F")
    d.txt(24, 115, "In parallelo (8–12 settimane)", size=9, color=ACCENT, style="B")
    d.txt(24, 122, "Fase 5 · Attivazione online (R9): discovery tecnica → sviluppo → firma → integrazione back office", size=10.5, color=NAVY, style="B", w=W - 48, h=6)
    d.txt(18, 146, "Condizione di go-live: nessun cambio DNS senza mappa 301 completa, collaudo e vecchio sito ancora consultabile.", size=9.5, color=GRAY, w=W - 36, h=5.5)
    d.draw_footer(13)

    # 14 — alternatives
    d.add_page(); d.bg(WHITE); d.heading("Perché Deep CMS, rispetto alle alternative", "Confronto")
    rows = [
        ["WordPress.com", "Plugin ancora a carico", "Non risolve R2"],
        ["Squarespace / Wix", "Struttura chiusa, export limitato", "Poco adatto a custom"],
        ["Webflow", "Add-on per funzioni avanzate", "Richiede competenze design"],
        ["Framer", "Nessun archivio contatti", "Non copre R4"],
        ["Shopify", "E-commerce first", "Fuori perimetro"],
        ["Headless", "Sito = progetto software", "Aumenta il presidio tecnico"],
        ["Deep CMS", "R1–R8 nativi/configurabili", "R9 custom come altrove"],
    ]
    d.table(18, 46, [62, 120, 120], ["Alternativa", "Limite per AF Energia", "Esito"], rows, font_size=8.8)
    d.txt(18, 150, "Criterio: non “il migliore in assoluto”, ma il minor numero di componenti custom e un solo interlocutore per il perimetro AF.", size=10, color=NAVY, style="B", w=W - 36, h=6)
    d.draw_footer(14)

    # 15 — investment
    d.add_page(); d.bg(WHITE); d.heading("Investimento: solo voci pubbliche", "Numeri")
    rows = [
        ["Deep CMS Pro — realizzazione", "da 1.500 € una tantum", "Listino pubblico"],
        ["Deep CMS Pro — gestione", "da 150 €/mese", "Listino pubblico"],
        ["Deep CMS self-service", "49 €/mese", "Listino pubblico"],
        ["Modulo attivazione + integrazioni", "Da preventivare", "Non pubblico"],
        ["Dominio", "Separato", "Listino pubblico"],
    ]
    d.table(18, 48, [120, 90, 92], ["Voce", "Importo (IVA esclusa)", "Fonte"], rows, font_size=9.2)
    d.txt(18, 118, "Come misureremo il ritorno (senza promesse di facciata)", size=11, color=NAVY, style="B")
    d.bullet_list(18, 126, [
        "Costo di gestione annuo del sito vs situazione attuale",
        "Tempo medio da lead a contratto firmato",
        "Quota di pratiche senza data-entry manuale",
        "Contratti attivati online e funnel per dispositivo",
    ], width=300, size=9.2, gap=7.5)
    d.draw_footer(15)

    # 16 — risks
    d.add_page(); d.bg(WHITE); d.heading("Rischi e mitigazioni", "Governance")
    rows = [
        ["Perdita posizioni SEO", "Mappa 301 1:1 + contenuti preservati + Search Console", "Media"],
        ["Funzioni WP non replicabili", "Inventario fase 0; moduli extra o servizi integrati", "Media"],
        ["Portale clienti legacy", "HTTPS/HSTS subito; progetto separato", "Alta (se ignorato)"],
        ["Vendor lock-in", "Clausole di export, portabilità, SLA e recesso", "Media"],
        ["Firma/conservazione", "Provider scelto con Compliance; verifica ARERA/GDPR", "Alta (se ignorato)"],
        ["Performance inferiori alle attese", "Misurazione su staging AF prima del go-live", "Bassa"],
    ]
    d.table(18, 46, [92, 170, 40], ["Rischio", "Mitigazione", "Priorità"], rows, font_size=8.7)
    d.draw_footer(16)

    # 17 — decisions
    d.add_page(); d.bg(NAVY_DARK); d.heading("Cosa chiediamo alla Direzione", "Prossimi passi", dark=True)
    asks = [
        ("01", "Via libera alla fase 0", "Discovery e piano di migrazione del sito istituzionale."),
        ("02", "Mandato per R9", "Discovery tecnica del modulo di attivazione online con IT, Commerciale e Compliance."),
        ("03", "Piano portale clienti", "HTTPS/HSTS immediato e valutazione separata di sostituzione/integrazione."),
        ("04", "Owner interno", "Un referente per contenuti e approvazioni, per sfruttare l'autonomia dell'editor."),
    ]
    y = 48
    for n, t, b in asks:
        d.set_fill_color(28, 48, 78)
        d.rect(18, y, W - 36, 26, style="F")
        d.txt(26, y + 5, n, size=15, color=(120, 220, 185), style="B")
        d.txt(52, y + 4, t, size=12, color=WHITE, style="B")
        d.txt(52, y + 13, b, size=9, color=(190, 210, 230), w=W - 80, h=5.5)
        y += 31
    d.txt(18, H - 16, "Grazie · discussione e domande", size=10, color=(160, 195, 220))
    d.draw_footer(17, dark=True)

    # 18 — sources
    d.add_page(); d.bg(WHITE); d.heading("Fonti e perimetro di verifica", "Appendice")
    d.txt(18, 44, "Fonti primarie", size=11, color=NAVY, style="B")
    d.bullet_list(18, 52, [
        "Assessment interno: analisi-ui-ux-tecnologica-afenergia.md (2/12/2026)",
        "deep-cms.com/it/blog/alternative-a-wordpress-per-un-sito-aziendale",
        "deep-cms.com/it/alternativa-wordpress/ · /it/tecnologia/ · /it/prezzi/",
        "deep-cms.com/it/blog/passare-da-wordpress-a-deepcms",
        "Dati di contesto: Patchstack, State of WordPress Security in 2026 (citato nella fonte)",
    ], width=300, size=9, gap=8.5)
    d.txt(18, 110, "Perimetro di verifica", size=11, color=NAVY, style="B")
    d.bullet_list(18, 118, [
        "Verificato: funzionalità e prezzi dalle pagine pubbliche del fornitore",
        "Da verificare: benchmark prestazionali su staging AF, condizioni contrattuali, export dati",
        "Da preventivare: modulo di attivazione, integrazioni, eventuale sostituzione portale",
        "Non stimati: risparmi, ricavi o incrementi percentuali (servono i dati AF)",
    ], width=300, size=9, gap=8.5)
    d.draw_footer(18)

    d.output(OUT)
    print("written", OUT)


if __name__ == "__main__":
    build()
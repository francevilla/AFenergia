# -*- coding: utf-8 -*-
"""Pitch executive 16:9 — A.F. Energia, il costo di non decidere.

Dieci slide, formato 13,333 x 7,5 pollici.
Il contenuto resta preliminare: quantifica il problema senza esporre
il piano implementativo delle soluzioni.
"""
from fpdf import FPDF

OUT = "reports/AF-Energia_Pitch_CostInazione.pdf"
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
AMBER_SOFT = (252, 244, 228)
RED = (176, 60, 55)
RED_SOFT = (250, 234, 232)

W, H = 338.7, 190.5
TOTAL = 10
FOOTER = "A.F. ENERGIA S.R.L.  ·  IL COSTO DI NON DECIDERE  ·  RISERVATO"


class Deck(FPDF):
    def __init__(self):
        super().__init__(orientation="L", format=(H, W), unit="mm")
        self.set_auto_page_break(False)
        self.set_margins(0, 0, 0)
        self.add_font("dv", "", f"{FONT_DIR}/DejaVuSans.ttf")
        self.add_font("dv", "B", f"{FONT_DIR}/DejaVuSans-Bold.ttf")
        self.add_font("dvs", "", f"{FONT_DIR}/DejaVuSerif.ttf")
        self.add_font("dvs", "B", f"{FONT_DIR}/DejaVuSerif-Bold.ttf")

    # ---------- primitive ----------
    def bg(self, color):
        self.set_fill_color(*color)
        self.rect(0, 0, W, H, style="F")

    def txt(self, x, y, text, size=10, color=DARK, style="", w=0, h=5.5, align="L"):
        self.set_xy(x, y)
        self.set_font("dv", style, size)
        self.set_text_color(*color)
        if w:
            self.multi_cell(w, h, text, align=align)
        else:
            self.cell(0, h, text, align=align)

    def txt_fit(self, x, y, w, max_h, text, size=10, min_size=7.0,
                color=DARK, style="", line_h=5.2, align="L"):
        """Scrive un blocco riducendo il corpo finché resta nel box assegnato."""
        chosen = size
        while chosen > min_size:
            self.set_font("dv", style, chosen)
            lines = self.multi_cell(w, line_h, text, dry_run=True, output="LINES", align=align)
            if len(lines) * line_h <= max_h:
                break
            chosen -= 0.25
        self.set_font("dv", style, chosen)
        lines = self.multi_cell(w, line_h, text, dry_run=True, output="LINES", align=align)
        if len(lines) * line_h > max_h + 0.2:
            raise ValueError(f"Testo fuori box ({x},{y}): {text[:60]}")
        self.set_xy(x, y)
        self.set_text_color(*color)
        self.multi_cell(w, line_h, text, align=align)
        return chosen

    def heading(self, title, kicker):
        self.txt(18, 11, kicker.upper(), size=8.3, color=ACCENT, style="B")
        size = 22
        self.set_font("dv", "B", size)
        while self.get_string_width(title) > W - 36 and size > 16:
            size -= 0.5
            self.set_font("dv", "B", size)
        self.txt(18, 19, title, size=size, color=NAVY, style="B")
        self.set_draw_color(*ACCENT)
        self.set_line_width(0.8)
        self.line(18, 34, 52, 34)

    def draw_footer(self, n, dark=False):
        self.set_draw_color(*(60, 80, 105) if dark else (220, 226, 232))
        self.set_line_width(0.2)
        self.line(18, H - 12, W - 18, H - 12)
        self.set_font("dv", "", 7)
        self.set_text_color(*(150, 170, 195) if dark else GRAY)
        self.set_xy(18, H - 10)
        self.cell(0, 5, FOOTER)
        self.set_xy(W - 42, H - 10)
        self.cell(0, 5, f"{n} / {TOTAL}", align="R")

    def card(self, x, y, w, h, title, body, accent=ACCENT, number=None,
             title_size=11, body_size=9.2, fill=WHITE):
        self.set_fill_color(*fill)
        self.set_draw_color(225, 230, 236)
        self.set_line_width(0.25)
        self.rect(x, y, w, h, style="DF")
        self.set_fill_color(*accent)
        self.rect(x, y, 2.2, h, style="F")
        tx = x + 7
        if number:
            self.txt(x + 7, y + 6, number, size=15, color=accent, style="B")
            tx = x + 24
        self.txt_fit(tx, y + 7, w - (tx - x) - 6, 13, title,
                     size=title_size, min_size=9, color=NAVY, style="B", line_h=5.8)
        self.txt_fit(x + 7, y + 24, w - 14, h - 30, body,
                     size=body_size, min_size=7.4, color=DARK, line_h=5.1)

    def pill(self, x, y, text, color=ACCENT, w=None):
        self.set_font("dv", "B", 7.5)
        width = self.get_string_width(text) + 8 if w is None else w
        self.set_fill_color(*color)
        self.rect(x, y, width, 7, style="F")
        self.set_xy(x, y + 0.7)
        self.set_text_color(*WHITE)
        self.cell(width, 5, text, align="C")
        return width

    def callout(self, x, y, w, h, label, text, fill=ACCENT_SOFT,
                accent=ACCENT, text_color=NAVY, size=11):
        self.set_fill_color(*fill)
        self.rect(x, y, w, h, style="F")
        self.set_fill_color(*accent)
        self.rect(x, y, 2.5, h, style="F")
        self.txt(x + 8, y + 4, label.upper(), size=7.8, color=accent, style="B")
        self.txt_fit(x + 8, y + 11, w - 16, h - 14, text,
                     size=size, min_size=8.5, color=text_color, style="B", line_h=5.8)

    def table(self, x, y, widths, headers, rows, font_size=8.0,
              header_h=8, row_heights=None, first_col_bold=True):
        total = sum(widths)
        self.set_fill_color(*NAVY)
        self.rect(x, y, total, header_h, style="F")
        cx = x
        for w, header in zip(widths, headers):
            self.txt(cx + 2, y + 1.8, header, size=font_size, color=WHITE, style="B", w=w - 4, h=4.5)
            cx += w
        cy = y + header_h
        for ri, row in enumerate(rows):
            if row_heights:
                rh = row_heights[ri]
            else:
                lines = 1
                for w, value in zip(widths, row):
                    self.set_font("dv", "", font_size)
                    n = len(self.multi_cell(w - 4, 4.5, str(value), dry_run=True, output="LINES"))
                    lines = max(lines, n)
                rh = lines * 4.5 + 3.4
            if ri % 2 == 0:
                self.set_fill_color(*LIGHT)
                self.rect(x, cy, total, rh, style="F")
            self.set_draw_color(225, 230, 236)
            self.set_line_width(0.15)
            self.line(x, cy + rh, x + total, cy + rh)
            cx = x
            for ci, (w, value) in enumerate(zip(widths, row)):
                self.txt(cx + 2, cy + 1.7, str(value), size=font_size,
                         color=NAVY if ci == 0 else DARK,
                         style="B" if ci == 0 and first_col_bold else "",
                         w=w - 4, h=4.5)
            cy += rh
        return cy


def build():
    d = Deck()
    d.set_title("A.F. Energia — Il costo di non decidere")
    d.set_author("Dicembre 2026")
    d.set_subject("Pitch executive riservato — assessment preliminare")
    d.set_keywords("AF Energia, costo dell'inazione, conversione digitale, assessment")

    # 1 — cover
    d.add_page()
    d.bg(NAVY_DARK)
    d.set_fill_color(*ACCENT)
    d.rect(18, 25, 42, 3, style="F")
    d.txt(18, 35, "A.F. ENERGIA S.R.L.", size=13, color=WHITE, style="B")
    d.txt(18, 45, "Assessment preliminare · Dicembre 2026", size=9.5, color=(180, 200, 220))
    d.set_font("dvs", "B", 31)
    d.set_text_color(*WHITE)
    d.set_xy(18, 64)
    d.multi_cell(205, 14, "Il costo di\nnon decidere", align="L")
    d.txt(18, 105, "Quanto vale, ogni anno, il digitale che non converte", size=13,
          color=(205, 220, 235), w=205, h=7)
    d.txt(18, 121, "E perché il momento di intervenire è adesso", size=10.5,
          color=(160, 190, 215), w=200, h=6)
    d.set_fill_color(24, 44, 73)
    d.rect(242, 58, 78, 82, style="F")
    d.set_fill_color(*ACCENT)
    d.rect(242, 58, 78, 2.5, style="F")
    d.txt(251, 69, "LA DIAGNOSI", size=8, color=(140, 220, 190), style="B")
    d.txt(251, 82, "0", size=24, color=WHITE, style="B")
    d.txt(251, 95, "contratti attivabili online", size=8.5, color=(195, 212, 230), w=60, h=4.8)
    d.set_draw_color(65, 90, 120)
    d.line(251, 109, 311, 109)
    d.txt(251, 115, "48/100", size=19, color=WHITE, style="B")
    d.txt(251, 127, "capacità di conversione", size=8.5, color=(195, 212, 230), w=60, h=4.8)
    d.set_draw_color(80, 105, 140)
    d.set_line_width(0.3)
    d.line(18, 150, W - 18, 150)
    d.txt(18, 155, "Destinatario: Amministratore Delegato / Direzione Generale", size=9,
          color=(185, 205, 225))
    d.txt(18, 163, "Documento riservato · Le stime economiche sono scenari, non consuntivi", size=9,
          color=(185, 205, 225))
    d.draw_footer(1, dark=True)

    # 2 — executive message
    d.add_page(); d.bg(WHITE)
    d.heading("Il paradosso: la parte difficile è già fatta", "Sintesi per il CEO")
    d.txt_fit(18, 44, 302, 26,
              "AF Energia sa conquistare la fiducia. Il sito, oggi, non sa trasformarla in contratto.",
              size=16, min_size=14, color=NAVY, style="B", line_h=7.4)
    cards = [
        ("0", "attivazioni online", "Ogni vendita dal sito passa da modulo, telefonata e carta."),
        ("48/100", "capacità di conversione", "Valutazione euristica su 7 dimensioni di esperienza."),
        ("10", "criticità tecniche", "Verificate sul sito; 7 dimensioni UX analizzate."),
        ("20,8%", "switching elettrico 2025", "Un cliente domestico su cinque cambia fornitore."),
    ]
    xs = [18, 95, 172, 249]
    for x, (value, label, body) in zip(xs, cards):
        d.set_fill_color(*LIGHT)
        d.rect(x, 79, 71, 59, style="F")
        d.txt(x + 6, 87, value, size=20, color=ACCENT if value != "0" else RED, style="B")
        d.txt_fit(x + 6, 102, 59, 10, label, size=9, min_size=8, color=NAVY, style="B", line_h=4.6)
        d.txt_fit(x + 6, 114, 59, 20, body, size=7.8, min_size=7.2, color=GRAY, line_h=4.3)
    d.callout(18, 149, 303, 22, "La domanda per la Direzione",
              "Non “quanto costa intervenire?”, ma “quanto costa continuare a non decidere?”", size=11.5)
    d.draw_footer(2)

    # 3 — broken journey
    d.add_page(); d.bg(WHITE)
    d.heading("La vendita si interrompe nel momento decisivo", "Il percorso del cliente")
    steps = [
        ("Scopri\nl'offerta", ACCENT),
        ("Scarica il PDF\nper il prezzo", AMBER),
        ("Compila modulo\ne allega bolletta", AMBER),
        ("Attendi la\nrichiamata", AMBER),
        ("Firma cartacea\no via PEC", RED),
        ("Attivazione\nmanuale", RED),
    ]
    x = 18
    widths = [45, 45, 45, 45, 45, 45]
    for i, ((label, color), w) in enumerate(zip(steps, widths)):
        d.set_fill_color(*color)
        d.rect(x, 58, w, 29, style="F")
        d.set_xy(x, 64)
        d.set_font("dv", "B", 8.6)
        d.set_text_color(*WHITE)
        d.multi_cell(w, 5.4, label, align="C")
        if i < len(steps) - 1:
            d.set_draw_color(*MID)
            d.set_line_width(0.8)
            d.line(x + w + 1, 72.5, x + w + 5, 72.5)
            d.set_fill_color(*MID)
            d.polygon([(x + w + 5, 72.5), (x + w + 3.5, 71.3), (x + w + 3.5, 73.7)], style="F")
        x += w + 6
    d.pill(112, 93, "IL CLIENTE PRONTO ADESSO ESCE QUI", color=RED, w=113)
    d.txt(18, 111, "Cosa significa per il business", size=11, color=NAVY, style="B")
    bullets = [
        "Chi vuole chiudere subito non può farlo: trova un concorrente che attiva online.",
        "Il commerciale ricostruisce i consumi da documenti cartacei: data-entry a basso valore.",
        "Su smartphone la frizione è massima: PDF, upload e moduli lunghi prima di qualsiasi prezzo.",
    ]
    for i, text in enumerate(bullets):
        yy = 120 + i * 10
        d.set_fill_color(*ACCENT)
        d.rect(18, yy + 1.6, 2.2, 2.2, style="F")
        d.txt_fit(25, yy, 296, 9, text, size=9.4, min_size=8.5, color=DARK, line_h=4.8)
    d.callout(18, 148, 303, 26, "Il punto",
              "Ogni passaggio chiede al cliente di aspettare. Il mercato gli offre di chiudere subito.",
              fill=RED_SOFT, accent=RED, size=10.5)
    d.draw_footer(3)

    # 4 — invisible loss
    d.add_page(); d.bg(WHITE)
    d.heading("La perdita che non compare nei report", "Il costo invisibile")
    d.set_fill_color(*NAVY_DARK)
    d.rect(18, 46, 139, 103, style="F")
    d.txt(27, 55, "LE 21:30, DAL DIVANO", size=8, color=(140, 220, 190), style="B")
    d.txt_fit(27, 67, 120, 43,
              "“Ho ricevuto una bolletta più alta. Cerco un'offerta, confronto il prezzo e vorrei attivare adesso.”",
              size=14, min_size=12, color=WHITE, style="B", line_h=7)
    d.txt_fit(27, 117, 120, 24,
              "Se il prezzo è in un PDF e l'attivazione è una telefonata, quel cliente non insiste: sceglie un altro.",
              size=9.2, min_size=8.2, color=(195, 212, 230), line_h=5)
    items = [
        ("01", "Non lascia un reclamo", "L'insoddisfazione non arriva al servizio clienti."),
        ("02", "Non diventa un lead", "Nessun modulo, nessun contatto, nessuna trattativa."),
        ("03", "Non entra nel controllo di gestione", "I sistemi registrano i contratti chiusi, non quelli abbandonati."),
    ]
    y = 46
    for number, title, body in items:
        d.txt(174, y, number, size=15, color=ACCENT, style="B")
        d.txt(200, y + 1, title, size=11.5, color=NAVY, style="B")
        d.txt_fit(200, y + 11, 120, 17, body, size=9, min_size=8, color=GRAY, line_h=4.8)
        y += 34
    d.callout(18, 148, 303, 26, "La conseguenza",
              "Una mancata crescita che rischiamo di attribuire al mercato, invece che all'attrito digitale.",
              size=10)
    d.draw_footer(4)

    # 5 — three damages
    d.add_page(); d.bg(WHITE)
    d.heading("Tre danni che si accumulano", "Il conto dell'inazione")
    cards = [
        ("01", "Commerciale", "RICORRENTE",
         "Domanda qualificata che non diventa contratto. I clienti non acquisiti non generano margine, passaparola né opportunità di servizi aggiuntivi.",
         RED),
        ("02", "Operativo", "RICORRENTE",
         "Lettura bollette, data-entry, documenti e inseguimento firma. Tempo sottratto a imprese, condomini e comunità energetiche.",
         AMBER),
        ("03", "Sicurezza e fiducia", "POTENZIALE",
         "Credenziali, consumi e documenti di pagamento su tecnologia legacy e link HTTP. Un incidente colpirebbe l'asset decisivo: la fiducia.",
         NAVY),
    ]
    for x, (number, title, pill, body, accent) in zip([18, 122, 226], cards):
        d.card(x, 47, 95, 101, title, body, accent=accent, number=number,
               title_size=11, body_size=9.2)
        d.pill(x + 7, 132, pill, color=accent)
    d.txt_fit(18, 156, 303, 16,
              "I primi due danni sono ricorrenti. Il terzo non è monetizzato: è un rischio attivo, non una voce di bilancio.",
              size=10, min_size=9, color=NAVY, style="B", line_h=5.2)
    d.draw_footer(5)

    # 6 — scenarios
    d.add_page(); d.bg(WHITE)
    d.heading("Quanto costa non decidere: tre scenari", "Ordini di grandezza")
    scenarios = [
        ("Prudente", "300 visite/mese · 2% · 150 €/cliente/anno", "~6 contratti/mese potenziali", "10.800 €", ACCENT),
        ("Realistico", "1.000 visite/mese · 3% · 150 €/cliente/anno", "~30 contratti/mese potenziali", "54.000 €", AMBER),
        ("Ambizioso", "2.500 visite/mese · 4% · 180 €/cliente/anno", "~100 contratti/mese potenziali", "216.000 €", RED),
    ]
    y = 47
    for name, assumptions, contracts, value, color in scenarios:
        d.set_fill_color(*LIGHT)
        d.rect(18, y, 184, 30, style="F")
        d.set_fill_color(*color)
        d.rect(18, y, 2.4, 30, style="F")
        d.txt(26, y + 4, name, size=10.5, color=NAVY, style="B")
        d.txt(26, y + 13, assumptions, size=7.9, color=GRAY)
        d.txt(26, y + 21, contracts, size=8.3, color=DARK, style="B")
        d.txt(133, y + 8, value, size=16, color=color, style="B")
        d.txt(133, y + 20, "valore/anno", size=7.4, color=GRAY)
        y += 33
    # chart
    d.set_fill_color(*LIGHT)
    d.rect(213, 47, 108, 96, style="F")
    d.txt(221, 54, "VALORE ANNUO NON ACQUISITO", size=7.3, color=GRAY, style="B")
    bars = [("Prudente", 10.8, "10,8k", ACCENT), ("Realistico", 54, "54k", AMBER), ("Ambizioso", 216, "216k", RED)]
    by = 70
    for label, val, val_label, color in bars:
        d.txt(221, by, label, size=8, color=NAVY, style="B")
        bw = max(4, 78 * val / 216)
        d.set_fill_color(*color)
        d.rect(221, by + 8, bw, 7, style="F")
        d.txt(221 + bw + 3, by + 7.5, val_label, size=8.5, color=color, style="B")
        by += 25
    d.txt_fit(221, 132, 90, 8, "Ipotesi dichiarate, non previsioni.", size=7.8,
              min_size=7.2, color=GRAY, style="B", line_h=4)
    d.callout(18, 145, 303, 24, "Il modello",
              "Traffico × conversione incrementale potenziale × valore cliente. Non è una perdita dimostrata: con i dati reali di AF Energia diventa un business case in una riunione.",
              size=9.8)
    d.txt(18, 171.5, "Riferimento storico 2018: ~20.000 utenze e ~400 nuove utenze/mese. Non sono dati correnti.",
          size=6.7, color=GRAY)
    d.draw_footer(6)

    # 7 — cost of delay
    d.add_page(); d.bg(WHITE)
    d.heading("Perché rimandare aumenta il conto", "Il costo del tempo")
    delays = [
        ("01", "Il divario competitivo si allarga",
         "I concorrenti non accumulano solo clienti: accumulano dati, apprendimento e capacità di conversione. La distanza non resta ferma."),
        ("02", "Il debito tecnico diventa più caro",
         "Più a lungo resta la pila legacy, più contenuti, URL, integrazioni e vincoli rendono complessa la modernizzazione."),
        ("03", "L'esposizione resta attiva ogni giorno",
         "Il portale clienti non è un rischio “rinviato”: finché resta com'è, credenziali e documenti restano nel perimetro esposto."),
    ]
    y = 47
    for i, (number, title, body) in enumerate(delays):
        fill = LIGHT if i < 2 else RED_SOFT
        d.set_fill_color(*fill)
        d.rect(18, y, 303, 31, style="F")
        d.txt(26, y + 6, number, size=16, color=RED if i == 2 else ACCENT, style="B")
        d.txt(54, y + 5, title, size=11.5, color=NAVY, style="B")
        d.txt_fit(54, y + 14, 258, 14, body, size=9, min_size=8, color=DARK, line_h=4.8)
        y += 35
    d.set_fill_color(*NAVY_DARK)
    d.rect(18, 155, 303, 17, style="F")
    d.txt_fit(27, 159, 285, 10,
              "Il costo dell'inazione non è lineare: si compone. Ogni mese di attesa si somma al precedente.",
              size=11, min_size=9.5, color=WHITE, style="B", line_h=5.4)
    d.draw_footer(7)

    # 8 — evidence
    d.add_page(); d.bg(WHITE)
    d.heading("Una diagnosi verificata, non un giudizio estetico", "Le evidenze")
    rows = [
        ["Vendita · T2", "Nessuna sottoscrizione online", "Domanda pronta persa"],
        ["Portale · T1", "HTTP + ASP.NET WebForms", "Rischio e fiducia"],
        ["Offerta · T3", "Prezzi solo in PDF", "Abbandono nel confronto"],
        ["Gestione · T4", "8+ moduli duplicati", "Costi di modifica"],
        ["Fiducia · UX", "Nessuna prova sociale", "Frenata prima del sì"],
        ["SEO/AI · T6–T8", "URL, llms.txt, schema", "Visibilità dispersa"],
    ]
    d.table(18, 46, [48, 122, 133], ["Area", "Evidenza", "Effetto"], rows,
            font_size=7.8, header_h=8, row_heights=[11.5] * 6)
    d.set_fill_color(*LIGHT)
    d.rect(18, 124, 303, 18, style="F")
    d.set_fill_color(*NAVY)
    d.circle(31, 133, 8, style="F")
    d.set_xy(21, 129.5)
    d.set_font("dv", "B", 9)
    d.set_text_color(*WHITE)
    d.cell(20, 6, "48", align="C")
    d.txt(45, 127, "CAPACITÀ DI CONVERSIONE: 48/100", size=8.5, color=NAVY, style="B")
    d.txt(45, 134, "Punteggi più bassi: prova sociale 3/10 · call to action 4/10 · frizione 4/10",
          size=7.8, color=GRAY)
    d.callout(18, 148, 303, 26, "Onestà metodologica",
              "Non misurati: analytics, Search Console, CRM, invii dei moduli e Core Web Vitals. I volumi economici restano ipotesi fino alla verifica sui dati AF.",
              fill=LIGHT, accent=GRAY, size=9.4)
    d.draw_footer(8)

    # 9 — direction, no implementation
    d.add_page(); d.bg(WHITE)
    d.heading("Tre movimenti. Il come si valida dentro AF Energia", "La direzione")
    moves = [
        ("01", "Togliere l'attrito dalla vendita",
         "Portare prezzo e possibilità di attivazione dove il cliente decide, senza obbligarlo a cambiare canale."),
        ("02", "Mettere in sicurezza e modernizzare",
         "Presidiare il perimetro che tratta dati sensibili e ridurre la dipendenza dalla tecnologia legacy."),
        ("03", "Rendere il marketing autonomo e misurabile",
         "Fare in modo che ogni campagna produca dati utili alla decisione, non soltanto traffico."),
    ]
    y = 46
    for number, title, body in moves:
        d.set_fill_color(*LIGHT)
        d.rect(18, y, 303, 31, style="F")
        d.set_fill_color(*ACCENT)
        d.rect(18, y, 24, 31, style="F")
        d.set_xy(18, y + 8)
        d.set_font("dv", "B", 14)
        d.set_text_color(*WHITE)
        d.cell(24, 8, number, align="C")
        d.txt(51, y + 5, title, size=11.5, color=NAVY, style="B")
        d.txt_fit(51, y + 14, 262, 14, body, size=9, min_size=8, color=DARK, line_h=4.8)
        y += 35
    d.callout(18, 148, 303, 26, "Perimetro di questo documento",
              "Non contiene architettura, fornitori, integrazioni o piano di remediation. Il piano richiede una discovery su gestionali, CRM, firma e vincoli ARERA/GDPR.",
              fill=AMBER_SOFT, accent=AMBER, size=9.4)
    d.draw_footer(9)

    # 10 — decision
    d.add_page(); d.bg(WHITE)
    d.heading("Due settimane per trasformare le ipotesi in numeri", "La decisione")
    deliverables = [
        ("01", "Business case validato",
         "Traffico, lead, conversioni, margine e tempi per pratica. Il costo dell'inazione diventa un numero della Direzione."),
        ("02", "Piano tecnico di massima",
         "Architettura target, dipendenze dai gestionali, perimetro del portale, opzioni di firma e conservazione."),
        ("03", "Roadmap economica",
         "Investimento per fasi, priorità per ritorno e criteri con cui misurare i risultati a 90 giorni."),
    ]
    for x, (number, title, body) in zip([18, 122, 226], deliverables):
        d.card(x, 47, 95, 80, title, body, accent=ACCENT, number=number,
               title_size=10.5, body_size=8.8)
    d.set_fill_color(*NAVY_DARK)
    d.rect(18, 136, 303, 27, style="F")
    d.txt(27, 142, "NESSUN IMPEGNO OLTRE LA FASE DI VERIFICA", size=8,
          color=(140, 220, 190), style="B")
    d.txt_fit(27, 150, 285, 11,
              "Quanto vale, per AF Energia, un altro anno di attesa?",
              size=14, min_size=12, color=WHITE, style="B", line_h=6)
    d.txt(18, 167,
          "Fonti: assessment interno 2/12/2026 · ARERA, Relazione 2026 (dati 2025) · ARERA 354/2025/I · Padova24Ore 2018 (storico).",
          size=6.6, color=GRAY)
    d.draw_footer(10)

    d.output(OUT)
    print("written", OUT)


if __name__ == "__main__":
    build()
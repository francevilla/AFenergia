# Analisi UI, UX, tecnologica e criticità — www.afenergia.it

**Data:** 2 dicembre 2026
**Perimetro:** home, offerte (Casa, Impresa, PLACET), Modulistica, Servizi, Contatti, Dicono di noi, Area Clienti, robots.txt, sitemap.
**Metodologia:** skill `cmo-page-cro`, `cmo-landing-page-audit`, `cmo-form-cro`, `cmo-signup-flow`, `cmo-technical-seo`, `cmo-site-architecture`, `geo-audit`, `design-taste-frontend` (repo `.agents/skills`).
**Legenda evidenze:** **[Fatto]** verificato sul sito · **[Giudizio]** valutazione UX · **[Ipotesi]** da testare.

---

## 1. Sintesi esecutiva

AF Energia è un fornitore regionale (Padova/Veneto) con un sito WordPress/Yoast ben tenuto a livello di contenuti istituzionali, trasparenza tariffaria (schede ARERA, condizioni economiche scaricabili) e identità territoriale. La criticità strutturale, però, è che **il sito non vende: raccoglie lead**. Il percorso principale è *leggi offerta → compila form "Richiedi offerta personalizzata" → allega bolletta → attendi telefonata → firma cartacea*.

Confermando l'osservazione del committente: **non esiste alcun funnel di sottoscrizione/attivazione contratto online**. I competitor diretti (A2A, Enel, Octopus, ecc.) offrono "Attiva online" in 5-10 minuti; il Portale Offerte ARERA rimanda al fornitore proprio per la sottoscrizione. Oggi AF Energia paga due volte questa assenza: perde i clienti digitali (mobile-first, under 45) e allunga il ciclo di vendita di quelli che acquisisce.

**Le 3 priorità assolute:**
1. **Funnel di sottoscrizione online** (POD/PDR, dati anagrafici, upload documento, firma OTP/FEQ) — impatto business diretto.
2. **Prezzi visibili sulle pagine offerta** (oggi solo PDF): è il primo motivo per cui un visitatore se ne va.
3. **Area Clienti in HTTP + ASP.NET WebForms legacy**: rischio sicurezza/GDPR e UX incoerente col sito vetrina.

---

## 2. Il funnel di conversione attuale (analisi `cmo-signup-flow`)

### Mappa del flusso "diventa cliente"

| Step | Canale | Frizione | Note |
|---|---|---|---|
| 1. Scopri l'offerta | Web | Bassa | Buone pagine Casa/Impresa/PLACET |
| 2. Valuta il prezzo | **PDF da scaricare** | **Alta** | Nessun prezzo in pagina; solo link a "Condizioni Economiche" |
| 3. Richiedi preventivo | Form popup (8+ varianti) | **Alta** | Upload bolletta, campi nascosti nel DOM, nessun preventivatore |
| 4. Attesa contatto | Telefono/email | **Alta** | "Ti chiamiamo noi", orari d'ufficio; nessuna conferma automatica visibile |
| 5. Firma contratto | Offline (cartaceo/PEC) | **Molto alta** | Nessuna firma digitale; modulistica = PDF da stampare |
| 6. Attivazione | Back office | — | Processo manuale |

**[Fatto]** Le uniche CTA transazionali del sito sono: `Richiedi offerta personalizzata`, `Ti chiamiamo noi`, `Scarica moduli`, `Chiama il numero verde`.
**[Fatto]** Non esiste una pagina "Attiva online", "Sottoscrivi" o "Contratto digitale" (verifica su menu, sitemap `page-sitemap.xml`, ricerca indicizzata).
**[Fatto]** La modulistica contrattuale (SEPA, voltura, subentro, recesso) è interamente cartacea: PDF da compilare e spedire/consegnare.

### Impatto (ipotesi da validare con dati analytics)
- Il 100% dei prospect "pronti ora" (solution/product-aware) è costretto a un canale a bassa conversione (form lungo + attesa + firma offline). È il bucket che i competitor convertono online.
- Stima di buonsenso: un funnel digitale ridurrebbe il time-to-contract da giorni a minuti e libererebbe il commerciale (che oggi fa data-entry da bollette) per attività a valore.

---

## 3. Analisi UX / CRO pagine (scorecard `cmo-page-cro`)

**Tipo pagina:** homepage + pagine servizio (non landing). **Obiettivo dichiarato (implicito):** richiesta offerta/lead. **Visitatore:** famiglie e PMI del territorio, misto freddo/caldo.

| # | Dimensione | Voto | Evidenza |
|---|---|---|---|
| 1 | Value proposition | **6/10** | "L'Energia di cui hai bisogno per la Casa e l'Impresa" è generica; i differenziatori reali (no call center, attivazione gratuita, no deposito, territorio) ci sono ma sono sotto la piega |
| 2 | Headline/subheadline | **5/10** | Hero = nome azienda + claim astratto; manca "offerta luce e gas a [prezzo/vantaggio] in [area]" |
| 3 | CTA | **4/10** | CTA primaria "Scopri l'offerta" (esplorativa, non transazionale); nessun "Attiva/Sottoscrivi"; il numero verde è in hero (bene) |
| 4 | Gerarchia/scannabilità | **5/10** | Home molto lunga (news, pillole, socialità, rating, popup) che diluisce l'offerta; le pagine offerta sono dense ma ben strutturate a sezioni |
| 5 | Prova sociale | **3/10** | **Nessuna testimonianza cliente, nessun rating/recensione, nessun numero clienti.** "Dicono di noi" è rassegna stampa ferma al 2018-2021; rating Cerved/ESG e Telethon sono prova istituzionale, non commerciale |
| 6 | Gestione obiezioni | **7/10** | Buona: FAQ dedicate, "Perché sceglierci" (no vincoli, no deposito, no call center), diritto di ripensamento, qualità commerciale |
| 7 | Frizione | **4/10** | Cookie banner TCF molto invasivo in testa a ogni pagina; popup multipli in home (Aquora, CER, truffe, rating, questionario); form con upload bolletta obbligatorio in alcune varianti |

**Punteggio complessivo (pesi doppi su 1-3): ~48/100** — ausilio al giudizio, non misura.

### Five-second test (homepage)
- **Cosa è?** Fornitore luce/gas ✔ (dal titolo e dalle sezioni CASA/IMPRESA)
- **Per chi?** Casa e Impresa ✔
- **Perché questo?** ✘ Non nel primo schermo (i vantaggi sono sotto la piega)
- **Cosa faccio dopo?** Parziale: "Scopri l'offerta" porta a leggere, non a comprare

### Fix now (ovvi, basso sforzo — non A/B test)
1. **[Fatto→Fix]** Aggiungere in home una fascia "Offerte" con **prezzo a partire da / spread / quota fissa** e CTA "Richiedi attivazione" (anche solo lead qualificata).
2. **[Fatto→Fix]** Inserire **3-5 testimonianze reali** (nome, zona, risparmio verificato) accanto alle CTA delle pagine offerta.
3. **[Fatto→Fix]** Ripulire la home: i popup istituzionali (rating 2020-2021, questionario 2020) sono datati e rumorosi; spostarli in "L'Azienda".
4. **[Giudizio→Fix]** CTA primaria delle pagine offerta da "Scopri l'offerta" a verbo transazionale ("Attiva luce e gas", "Calcola la tua offerta").
5. **[Fatto→Fix]** "Dicono di noi" ferma al 2021: o si aggiorna o si fonde con News.

---

## 4. Analisi form (`cmo-form-cro`)

**[Fatto]** Il sito implementa **almeno 8 varianti dello stesso form** in popup (CER, Energy Saving, Wall Box, Gas Tutela, Gas PLACET, Gas Impresa, Luce PLACET, Luce Impresa, Gas Casa, Luce Casa, Caldaia ECO4YOU, "Ti chiamiamo noi") replicate nel footer di **ogni pagina**. Questo è debito tecnico e di manutenzione: ogni modifica va ripetuta N volte.

| Campo/elemento | Valutazione | Raccomandazione |
|---|---|---|
| Upload bolletta "completa" | Frizione alta ma **coerente col modello a preventivo**; in home è opzionale, in pagina Casa è presentato come richiesto | Tenerlo nel flusso preventivo, ma **non nel primo contatto**: prima email/telefono + CAP, bolletta dopo |
| Checkbox privacy con testo lungo | Conforme ma fonde "presa visione" e "consenso al trattamento" | Separare informativa (link) da consenso; marketing opt-in separato e non pre-spuntato |
| "Ti chiamiamo noi" (Quando/Orario) | Buona idea (callback) ma senza promessa di tempo | Aggiungere SLA vero ("entro 1 giorno lavorativo") e conferma via email/SMS |
| Pulsante/esito | Non verificabile (no invio per policy) | Tracciare `form_start`, `form_submit`, errori per campo, per device |
| CAPTCHA/honeypot | Non verificabile | Preferire honeypot/rate-limit invisibili |

**Raccomandazione strutturale:** un solo componente form parametrico per `offerta` (niente 8 copie), con tracciamento analytics per step.

---

## 5. UI / design (`design-taste-frontend` + `cmo-landing-page-audit`)

**Punti di forza [Fatto/Giudizio]**
- Identità coerente (logo "mezza luna", palette, icone SVG proprietarie luce/gas), fotografie reali di territorio/sponsorizzazioni: non è un template anonimo.
- Tabelle fasce orarie F1/F2/F3 e sezione "composizione del prezzo" chiare e utili.
- Skip link "Salta ai contenuti", link telefonici `tel:` presenti, badge App Store/Play.

**Criticità**
- **[Fatto] Cookie banner TCF (Complianz) in cima al documento**: è il primo contenuto di ogni pagina; su mobile occupa il primo schermo e spinge la CTA sotto la piega. Non è un motivo per rimuoverlo (obbligo di legge), ma va verificato che non copra l'hero e che il consenso non blocchi il rendering.
- **[Fatto] Popup multipli** (promo Aquora con `?pid=37613`, avvisi truffa, rating, questionari 2020): stratificati, alcuni con data 2020-2021 ancora in home → percezione di sito non manutenuto.
- **[Giudizio] Home troppo lunga e "a sezioni uguali"**: manca un ritmo gerarchico (una sezione = un messaggio). Le 8 pillole di risparmio in home duplicano una pagina dedicata (`pillole-del-risparmio`): tolgono spazio all'offerta.
- **[Fatto] Incoerenza di date/versioni**: documenti contrattuali 2024-2025 convivono con news 2026 e moduli 2020; manca una governance editoriale visibile ("ultimo aggiornamento").
- **[Giudizio] Tipografia/gerarchia titoli**: uso massiccio di MAIUSCOLO e heading annidati (H2→H5) più per stile che per struttura; impatta scannabilità e SEO semantica.
- **[Ipotesi] Immagini**: nomi file SEO-friendly e molte JPG 2021-2022 non ottimizzate (no `srcset`/WebP verificabile dal solo HTML fetchato): probabile peso pagina alto su mobile → verificare con PageSpeed.

---

## 6. Analisi tecnologica (`cmo-technical-seo`, `cmo-site-architecture`)

### Stack rilevato [Fatto]
- **CMS:** WordPress (path `/wp-content/uploads/`), tema custom (asset Sketch: "Created with Sketch").
- **SEO:** Yoast (`robots.txt` con blocco `START YOAST`, `sitemap_index.xml` → post/page/blocks/post_tag sitemap). `robots.txt` corretto: `Disallow:` vuoto + sitemap assoluta.
- **Privacy:** Complianz (TCF, cookie policy UE) — buono per compliance.
- **Portale clienti:** sottodominio separato `areaclienti.afenergia.it` in **ASP.NET WebForms** (`.aspx`, `HtmlEditorRepository`, viewstate-era), raggiungibile via **HTTP non HTTPS** dai link del sito (`http://areaclienti.afenergia.it/Guest/ProntoSportello.aspx`). Il fetch reindirizza a HTTPS ma il link in pagina resta `http://`.
- **Integrazioni:** app mobile iOS/Android, ARERA/Portale Offerte (link esterno), Cerved.

### Criticità tecniche, ordinate per gravità

| # | Criticità | Gravità | Evidenza / Fix |
|---|---|---|---|
| T1 | **Area Clienti in HTTP e tecnologia WebForms legacy** | **Alta** | Link `http://` dal sito vetrina: rischio mixed-content/downgrade, warning browser, fiducia; GDPR (credenziali/bollette). Fix: HTTPS forzato + HSTS sul sottodominio, poi roadmap di riscrittura del portale |
| T2 | **Nessuna sottoscrizione online** | **Alta (business)** | Vedi §2. Fix: modulo contrattuale digitale con POD/PDR, upload documento, riepilogo offerta, OTP/FEQ, invio a CRM/ERP |
| T3 | **Prezzi solo in PDF** | **Alta (CRO/SEO)** | Le pagine offerta non contengono il prezzo; impossibile comparare e scarsa indicizzabilità delle condizioni. Fix: tabella HTML con spread/quota fissa/esempio di spesa + PDF come approfondimento |
| T4 | **8+ form duplicati nel DOM di ogni pagina** | Media | Peso HTML, manutenzione, rischio incoerenza privacy. Fix: un componente unico parametrico |
| T5 | **Popup multipli e datati** | Media | Rumore UX e CLS potenziale. Fix: max 1 popup contestuale, dismettere 2020-2021 |
| T6 | **Sitemap con URL senza slash e `lastmod` potenzialmente gonfiati** | Media-bassa | `offerta-luce-gas-impresa` (no slash) vs `offerta-luce-gas-casa/` (slash) → rischio duplicati/canonical incoerenti; home `lastmod` 2026-10-12. Fix: policy unica trailing-slash + 301, `lastmod` da data reale di modifica |
| T7 | **`llms.txt` assente** | Media-bassa (GEO) | Fetch 404/fallito. Fix: generare `llms.txt`/`llms-full.txt` (skill `geo-fix-llmstxt`) con offerte, contatti, FAQ |
| T8 | **Dati strutturati non verificati** | Da verificare | Yoast emette Organization/WebSite di base; mancano verosimilmente `Product/Offer`, `FAQPage`, `LocalBusiness`, `BreadcrumbList`. Fix: audit schema (skill `cmo-schema-markup`) |
| T9 | **Performance/Core Web Vitals non misurabili da qui** | Da verificare | Sandbox senza Chrome/PSI. Fix: run PageSpeed Insights mobile su home + pagina Casa (LCP/INP/CLS) |
| T10 | **Hreflang/lingua** | Bassa | Sito solo IT, `<html lang>` da verificare; nessun problema se non ci sono versioni estere |

### Architettura/navigazione
- **[Fatto]** Menu: 6 macro-voci + utility. Buona profondità (≤3 click per le pagine chiave). Etichette "Offerte Luce e Gas", "Efficientamento", "Ambiente" sono `<a href="#">` contenitore: accettabile solo se i figli sono crawlable (lo sono).
- **[Fatto]** Coesistenza di URL legacy senza slash (`/offerta-luce-gas-impresa`, `/servizi/bollette/`) e con slash: normalizzare.
- **[Fatto]** Footer molto ricco di link (tutto il menu ripetuto): ok, ma manca una colonna "legale/ARERA" ordinata.
- **[Giudizio]** Manca una pagina "Come attivare / switch in 3 passi" che spieghi il processo (oggi frammentato tra FAQ, servizi e modulistica): sarebbe il ponte naturale verso il futuro funnel digitale.

---

## 7. GEO / AI-readiness (`geo-audit` sintetico)

- **[Fatto]** `robots.txt` aperto a tutti i crawler; nessuna regola specifica AI (scelta legittima).
- **[Fatto]** `llms.txt` assente.
- **[Giudizio]** Contenuti molto "quotabili" (FAQ, fasce orarie, definizioni PLACET) ma senza markup FAQ/HowTo e senza una pagina di sintesi: le AI faticano a estrarre risposte affidabili su prezzi e attivazione.
- **Fix prioritari:** `llms.txt`, schema `FAQPage`/`Offer`/`LocalBusiness`, pagina "Attivazione e switching: tempi e passaggi" con risposte dirette.

---

## 8. Piano d'azione prioritizzato (impatto ÷ sforzo)

| # | Intervento | Impatto | Sforzo | Tipo |
|---|---|---|---|---|
| 1 | **Funnel "Attiva online"** (POD/PDR + anagrafica + upload doc + riepilogo + firma OTP/FEQ + back office) | Altissimo | L | Progetto |
| 2 | **Prezzi in HTML** su Casa/Impresa/PLACET + CTA "Attiva/Calcola" | Alto | M | Fix now |
| 3 | **HTTPS + HSTS su Area Clienti** e roadmap riscrittura portale | Alto | M | Fix now (sicurezza) |
| 4 | Testimonianze/recensioni reali vicino alle CTA + numeri clienti se disponibili | Alto | S | Fix now |
| 5 | Un solo form parametrico + tracking eventi + SLA callback dichiarato | Alto | M | Fix now |
| 6 | Bonifica popup/home (rimuovere 2020-21), una sezione = un messaggio | Medio | S | Fix now |
| 7 | Normalizzazione URL/trailing slash + `lastmod` reali + schema Offer/FAQ/LocalBusiness | Medio | M | Tecnico |
| 8 | `llms.txt` + pagina "Come passare ad AF Energia" | Medio | S | GEO |
| 9 | Run PageSpeed/CrUX mobile e piano CWV (immagini WebP/srcset, cache/CDN) | Medio | M | Da misurare |
| 10 | A/B test (solo dopo i fix): CTA "Attiva online" vs "Richiedi offerta"; preventivatore vs upload bolletta | — | M | Test |

---

## 9. Cosa non è stato possibile verificare (gap dichiarati)

- **Core Web Vitals / PageSpeed reali:** sandbox senza accesso diretto a Chrome/PSI; serve un run esterno su home e pagina Casa (mobile).
- **HTML sorgente completo:** analisi basata su rendering testuale; verificare `<head>` (title, description, canonical, lang), schema JSON-LD e `srcset` con un crawl (es. Screaming Frog) prima degli interventi T6/T8.
- **Comportamento dei form** (validazione, errori, thank-you, tracciamento): non inviati per policy; serve accesso analytics/CRM.
- **Dati di traffico e conversione:** nessuna metrica fornita; tutte le priorità "test" richiedono volumi per essere dimensionate (`cmo-ab-testing`).
- **App mobile:** citata solo la presenza store; fuori perimetro.

---

### Skill utilizzate
`cmo-page-cro` (scorecard 7 dimensioni, five-second test, fix-now/test) · `cmo-landing-page-audit` (primo schermo, mobile, trust, consent) · `cmo-form-cro` (audit campi, varianti, misurazione) · `cmo-signup-flow` (mappa funnel, decisioni di commitment) · `cmo-technical-seo` (robots/sitemap/WordPress/head/CWV) · `cmo-site-architecture` (URL, navigazione, profondità) · `geo-audit` (crawler AI, llms.txt, citabilità) · `design-taste-frontend` (gerarchia visiva, una sezione/un messaggio, fotografia reale).
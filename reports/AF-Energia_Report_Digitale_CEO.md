# A.F. Energia S.r.l.
## Il canale digitale come leva commerciale
### Report di assessment UI/UX, esperienza cliente e tecnologia — Dicembre 2026

**Destinatario:** Amministratore Delegato / Direzione Generale
**Perimetro:** www.afenergia.it, portale clienti, journey di acquisizione e attivazione
**Classificazione:** Riservato — uso interno

---

## Executive summary

**Il sito di AF Energia informa bene, ma non vende: oggi l'azienda non può acquisire un cliente online, e questo è il principale limite alla crescita commerciale digitale.** Il patrimonio di fiducia costruito sul territorio (assistenza diretta senza call center, attivazione gratuita, radicamento nel Padovano) è reale e differenziante, ma si ferma sulla soglia del digitale: il percorso d'acquisto si interrompe esattamente nel momento in cui il cliente è pronto a firmare.

L'assessment, condotto con metodologie strutturate di conversion optimization, technical SEO e design review, restituisce un quadro di **buona solidità editoriale e di compliance** (trasparenza tariffaria ARERA, cookie policy TCF, contenuti chiari) a fronte di **tre gap strategici**: assenza di sottoscrizione online, prezzi non visibili sul web, portale clienti su tecnologia datata e raggiungibile anche via HTTP non cifrato. Sono gap superabili con interventi noti e a rischio contenuto, non con una riscrittura indiscriminata.

**Si chiede alla Direzione una decisione e due deleghe:** via libera al progetto di attivazione online dei contratti; sponsorship della Direzione Commerciale per la pubblicazione dei prezzi; incarico all'IT per la messa in sicurezza e il piano di modernizzazione del portale clienti. Il piano operativo proposto è articolato su 90 giorni, con owner e misure di successo per ciascun intervento.

---

## 1. Il quadro in una pagina

| Dimensione valutata | Giudizio | Evidenza principale |
|---|---|---|
| Solidità dei contenuti e trasparenza | **Buona** | Condizioni economiche, schede ARERA, FAQ, manuale cliente |
| Differenziazione competitiva | **Buona, sottoutilizzata** | "Nessun call center", no deposito, no vincoli: reali ma sotto la prima schermata |
| Capacità di convertire il visitatore in cliente | **Insufficiente** | Nessuna sottoscrizione online; solo richiesta di preventivo |
| Esperienza mobile e primo impatto | **Da migliorare** | Cookie banner + popup multipli prima dell'offerta |
| Fiducia e prova sociale | **Debole** | Nessuna testimonianza cliente; rassegna stampa ferma al 2021 |
| Infrastruttura e sicurezza percepita | **A rischio** | Area Clienti in HTTP, tecnologia WebForms legacy |
| Visibilità sui motori e sull'AI search | **Discreta, con margini** | robots/sitemap corretti; prezzi solo in PDF; `llms.txt` assente |

*Nota metodologica: i giudizi sono valutazioni esperte su evidenze verificate, non misurazioni di traffico. I voti analitici completi sono in appendice.*

---

## 2. La constatazione centrale: il digitale si ferma prima del contratto

Abbiamo mappato l'intero percorso che un nuovo cliente deve oggi compiere:

**Scoperta dell'offerta → valutazione del prezzo (solo PDF da scaricare) → modulo "Richiedi offerta personalizzata" con upload della bolletta → attesa di essere richiamati → firma cartacea o via PEC → attivazione manuale.**

Tre conseguenze economiche:

1. **Perdita dei clienti "pronti adesso".** Chi cerca "offerta luce e gas" la sera da smartphone non può concludere: o compila un modulo lungo con allegato, o rimanda. I principali operatori concorrenti chiudono la vendita online in 5–10 minuti; il Portale Offerte ARERA, dopo il confronto, rimanda al fornitore proprio per la sottoscrizione. Siamo l'anello mancante.
2. **Costo commerciale più alto per contratto.** Il commerciale oggi ricostruisce i dati di consumo da bollette cartacee/PDF e insegue la firma: attività a basso valore che un flusso digitale automatizzerebbe, liberando tempo per la vendita consulenziale (imprese, condomini, CER).
3. **Frizione massima proprio sul mobile**, dove si forma la domanda consumer: upload di un file fino a 2 MB, moduli replicati, nessuna alternativa "senza bolletta" per chi vuole solo attivare.

**Non è un problema di marketing: è un problema di canale di vendita.**

---

## 3. Le altre criticità che incidono sul fatturato

### 3.1 I prezzi non sono sul sito
Le pagine Casa, Impresa e PLACET descrivono bene struttura e condizioni, ma il prezzo vive solo nei PDF "Condizioni Economiche". Il cliente non può confrontare, il motore di ricerca non può indicizzare l'offerta, e ogni visita qualificata termina in un download invece che in una trattativa. **Pubblicare prezzo/spread/quota fissa ed esempio di spesa in HTML è l'intervento a più alto rapporto beneficio/sforzo dell'intero assessment.**

### 3.2 Il capitale di fiducia non è esposto dove serve
AF Energia ha asset reputazionali invidiabili per una PMI (rating Cerved, valutazione ESG, Telethon, sport e territorio), ma **manca la prova sociale commerciale**: nessuna voce di cliente, nessuna storia di risparmio, nessun numero di famiglie servite. Sul web, la fiducia "di chi è già cliente" converte più della fiducia istituzionale.

### 3.3 Il primo impatto digitale è datato e affollato
Banner cookie TCF completo, popup promozionali e istituzionali sovrapposti, comunicati 2020–2021 ancora in home: il messaggio commerciale (l'offerta) arriva dopo il rumore. Su mobile, la prima schermata non risponde alla domanda decisiva: "perché AF Energia, e a che prezzo?".

### 3.4 Il portale clienti è un rischio, non solo un limite estetico
Il portale `areaclienti.afenergia.it` è raggiungibile dai link del sito in **HTTP non cifrato** (il redirect a HTTPS esiste, ma il link pubblico resta in chiaro) e poggia su tecnologia **ASP.NET WebForms** di generazione precedente. Per un servizio che tratta credenziali, consumi e bollette, questo significa: warning dei browser, rischio di intercettazione sul primo hop, percezione di scarsa sicurezza, costi crescenti di manutenzione. Va messo in sicurezza subito e ammodernato per fasi.

---

## 4. Cosa proponiamo: tre decisioni

| # | Decisione richiesta | Sponsor | Beneficio atteso | Orizzonte |
|---|---|---|---|---|
| D1 | **Attivazione contratto online** per Luce/Gas (Casa e piccoli usi): POD/PDR, anagrafica, upload documento, riepilogo offerta, firma con OTP, instradamento al back office | Direzione Generale + Commerciale | Nuovo canale di vendita; time-to-contract da giorni a minuti; meno data-entry | 90–120 giorni (MVP) |
| D2 | **Pubblicazione dei prezzi in HTML** su tutte le pagine offerta, con CTA "Attiva online" / "Calcola la tua offerta" | Direzione Commerciale | Più lead qualificati, migliore posizionamento, meno richieste ripetitive | 30 giorni |
| D3 | **HTTPS forzato + HSTS sul portale clienti** e piano di ammodernamento per fasi | Direzione IT | Riduzione rischio sicurezza/GDPR e reputazionale | 15 giorni (sicurezza); 6–12 mesi (rinnovo) |

---

## 5. Piano operativo 90 giorni

| # | Azione | Owner | Misura di successo | Entro |
|---|---|---|---|---|
| 1 | HTTPS/HSTS su `areaclienti` + correzione link dal sito | IT | 100% accessi HTTPS, nessun link `http://` | 15 gg |
| 2 | Prezzi in HTML (Casa, Impresa, PLACET) + PDF come approfondimento | Commerciale + Web | Pagine pubblicate; richieste preventivo tracciate | 30 gg |
| 3 | Bonifica home: dismissione popup/contenuti 2020–21; una sezione = un messaggio; CTA primaria "Attiva/Calcola" | Marketing + Web | Primo schermo mobile con offerta e CTA; riduzione popup a 1 | 30 gg |
| 4 | Un solo modulo parametrico per tutte le offerte + tracciamento eventi (inizio, invio, errore) e SLA di richiamata dichiarato | Web + Commerciale | Moduli unificati; baseline conversioni per device | 45 gg |
| 5 | Blocco testimonianze clienti (3–5 reali) e numeri aziendali verificabili vicino alle CTA | Marketing | Pubblicato su home e pagine offerta | 45 gg |
| 6 | MVP attivazione online (D1) con back office e firma OTP | IT + Commerciale + Compliance | Primi contratti attivati end-to-end online | 90–120 gg |
| 7 | Fondamenta tecniche: URL/trailing-slash uniformi, dati strutturati Offer/FAQ/LocalBusiness, `llms.txt`, misura PageSpeed mobile | Web/SEO | Errori corretti; baseline Core Web Vitals | 60 gg |

**Regola di governance:** i fix ovvi (1–5, 7) si implementano direttamente; gli A/B test si riservano alle scelte realmente incerte (es. "Attiva online" vs "Richiedi offerta" come CTA primaria) una volta disponibili volumi sufficienti.

---

## 6. Come sarà misurato il ritorno

Senza dati analytics non è corretto promettere incrementi percentuali. Il piano istituisce la misurazione prima della valutazione:

- **Funnel digitale:** visite pagine offerta → inizio modulo → invio → contratto attivato, per dispositivo e per offerta.
- **Efficienza commerciale:** tempo medio da lead a contratto firmato; quota di contratti attivati senza intervento manuale; tempo commerciale per pratica.
- **Qualità della domanda:** quota di lead con bolletta/POD completi; tasso di richiamata rispettato entro SLA.
- **Visibilità:** posizionamento e traffico sulle pagine offerta dopo la pubblicazione dei prezzi; presenza nelle risposte AI sulle query "fornitore luce gas [area]".

**Decisione di investimento successiva** (post 90 giorni): dimensionare il completamento del portale clienti self-service (bollette, pagamenti, volture, autoletture già parzialmente presenti) sulla base dei risultati del MVP.

---

## Appendice A — Valutazione analitica delle pagine (metodo `cmo-page-cro`)

Scala 0–10; dimensioni 1–3 pesate doppio nel punteggio complessivo. Punteggio complessivo **48/100** (ausilio al giudizio, non misurazione).

| Dimensione | Voto | Evidenza sintetica |
|---|---|---|
| Proposta di valore | 6 | Claim generico in hero; differenziatori reali sotto la piega |
| Titoli ed efficacia del messaggio | 5 | Hero = brand + claim astratto, nessun riferimento a prezzo/territorio |
| Call to action | 4 | Solo "Scopri l'offerta"; nessuna azione transazionale |
| Gerarchia e leggibilità | 5 | Home lunga; sezioni ripetitive; pagine offerta dense ma chiare |
| Prova sociale | 3 | Nessuna testimonianza; rassegna stampa non aggiornata |
| Gestione obiezioni | 7 | Buone FAQ, ripensamento, "perché sceglierci" |
| Frizione | 4 | Cookie/popup; upload bolletta; assenza di self-service |

## Appendice B — Sintesi tecnica

- **Stack:** WordPress + tema custom; Yoast SEO (robots.txt e sitemap corretti); Complianz/TCF per il consenso; portale clienti separato in ASP.NET WebForms.
- **Sicurezza:** link pubblici in HTTP verso il portale clienti; intervento HTTPS/HSTS immediato.
- **SEO/architettura:** profondità di navigazione buona (≤3 click); URL con/senza slash finale da uniformare; `lastmod` di sitemap da verificare; dati strutturati Offer/FAQ/LocalBusiness da completare; `llms.txt` assente.
- **Performance:** non misurabile dall'ambiente di assessment; previsto run PageSpeed Insights mobile su home e pagina Casa prima/dopo gli interventi.

## Appendice C — Metodo, fonti e limiti

Assessment condotto il 2 dicembre 2026 sul sito pubblico (home, Casa, Impresa, PLACET, Modulistica, Servizi, Contatti, Dicono di noi, Area Clienti, robots.txt, sitemap) con le metodologie di conversion rate optimization, signup-flow analysis, technical SEO, site architecture, GEO/AI-readiness e design review. **Limiti:** nessuna metrica di traffico o conversione fornita; moduli non inviati (nessun dato di test nel CRM); Core Web Vitals da misurare con strumenti esterni; analisi dell'app mobile fuori perimetro. Tutte le affermazioni sul sito sono verificate; le valutazioni sono etichettate come giudizi; nessuna stima di incremento è presentata come dato certo.

*Report predisposto a supporto delle decisioni della Direzione. Documento riservato.*
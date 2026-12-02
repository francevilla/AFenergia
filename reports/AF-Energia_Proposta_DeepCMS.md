# A.F. Energia S.r.l.
## Valutazione di fattibilità: migrazione del sito istituzionale da WordPress a Deep CMS
### Analisi tecnica, architettura target e piano di lavoro

**Destinatario:** Direzione Generale / Direzione IT
**Redatto da:** [Proponente]
**Data:** Dicembre 2026
**Riferimenti:** `analisi-ui-ux-tecnologica-afenergia.md` (assessment del 2/12/2026) · documentazione pubblica Deep CMS
**Classificazione:** Riservato

---

## 1. Scopo e perimetro

Questo documento valuta se e come **Deep CMS** possa sostituire l'attuale installazione WordPress di www.afenergia.it, alla luce delle criticità rilevate nell'assessment tecnico del 2 dicembre 2026. Non è una proposta commerciale del fornitore: è una valutazione tecnica di fattibilità, con i limiti e i punti aperti dichiarati.

Perimetro:
- **incluso:** sito istituzionale, pagine offerta, news/blog, modulistica, moduli di contatto e lead, SEO tecnica, cookie/consensi, statistiche;
- **escluso (trattato a parte):** portale clienti `areaclienti.afenergia.it` (bollette, consumi, autoletture), app mobile, sistemi gestionali/ERP;
- **da progettare:** eventuale flusso di sottoscrizione online dei contratti.

---

## 2. Requisiti emersi dall'assessment

L'assessment ha prodotto 10 criticità tecniche (T1–T10) e una criticità di business. Da esse derivano i requisiti che una nuova piattaforma deve soddisfare:

| # | Requisito | Origine |
|---|---|---|
| R1 | HTTPS e header di sicurezza su tutto il perimetro pubblico | T1 |
| R2 | Eliminare la dipendenza da plugin di terzi per SEO, consensi, moduli, statistiche | T4, T5, stack WP |
| R3 | Prezzi e condizioni delle offerte come contenuti strutturati, non PDF | T3 |
| R4 | Un solo modello di modulo parametrico per tutte le offerte, con routing e archivio | T4 |
| R5 | Sitemap, canonical, hreflang e URL coerenti gestiti dalla piattaforma | T6 |
| R6 | `llms.txt` e dati strutturati JSON-LD senza plugin | T7, T8, GEO |
| R7 | HTML server-rendered, immagini responsive/WebP, caching/CDN | T9 |
| R8 | Autonomia editoriale con bozze, revisioni, permessi | T5, governance |
| R9 | Possibilità di un flusso di attivazione contratto online (modulo custom) | T2 |
| R10 | Migrazione senza perdita di URL indicizzati (redirect 301 1:1) | T6, rischio SEO |

---

## 3. Che cos'è Deep CMS (fatti verificati)

Dalle fonti pubbliche del fornitore (consultate il 2/12/2026):

- CMS gestito sviluppato da **Deep Marketing** (Italia); non esegue PHP e non usa plugin WordPress.
- Include: editor visuale con modelli e varianti, blog e collezioni con campi personalizzati, moduli con archivio messaggi nel pannello, cookie bar e registro consensi con ricevute, statistiche senza cookie, area riservata con accesso via link personale, multilingua con indirizzi/metadati/hreflang, bozze/revisioni/permessi, accesso MCP per aggiornamenti via AI con registro delle modifiche.
- SEO tecnica: JSON-LD generato per pagine/articoli/collezioni, sitemap automatica, `llms.txt`, controllo di presenza di titolo e descrizione prima della pubblicazione.
- Infrastruttura: pagine servite da Cloudflare, immagini WebP con varianti responsive, HTML con contenuti già presenti (non ricostruiti via JS), header di sicurezza (HSTS, CSP, X-Frame-Options, ecc.), moduli protetti da Cloudflare Turnstile.
- Prezzi pubblici (IVA esclusa): **Deep CMS 49 €/mese per sito**; **Deep CMS Pro** (progettazione e gestione) da **1.500 € una tantum + 150 €/mese**; e-commerce e altri moduli extra **a preventivo**.

**Nota:** i benchmark prestazionali pubblicati dal fornitore (Lighthouse 99/100/100/94 su un sito terzo) sono un riferimento, non una garanzia per AF Energia: andranno misurati sullo staging AF.

---

## 4. Copertura dei requisiti

| Requisito | Copertura Deep CMS | Tipo |
|---|---|---|
| R1 HTTPS/header | Nativo su tutto il sito gestito | Piattaforma |
| R2 No plugin | Funzioni integrate e aggiornate centralmente | Piattaforma |
| R3 Prezzi strutturati | Collezioni con campi personalizzati + modello di pagina | Configurazione |
| R4 Modulo unico | Moduli nativi con routing per reparto e archivio | Configurazione |
| R5 URL/sitemap/hreflang | Gestione nativa | Piattaforma |
| R6 `llms.txt` + JSON-LD | Generazione nativa | Piattaforma |
| R7 Performance | Cloudflare + WebP responsive + SSR | Piattaforma (da misurare) |
| R8 Autonomia editoriale | Editor, bozze, revisioni, permessi | Piattaforma |
| R9 Attivazione online | **Non inclusa**: richiede modulo custom e integrazione con back office/firma | Sviluppo a parte |
| R10 Redirect 301 | Da predisporre in migrazione (la guida ufficiale del fornitore lo prescrive) | Progetto di migrazione |

**Conclusione di fattibilità:** i requisiti R1–R8 sono coperti dalla piattaforma o dalla sua configurazione. R10 è un'attività di progetto standard. **R9 è il vero sviluppo custom** e va valutato e quotato separatamente: è anche il requisito con il maggior impatto sul business.

---

## 5. Cosa Deep CMS non risolve (limiti espliciti)

1. **Il portale bollette/consumi non è un CMS.** L'attuale `areaclienti.afenergia.it` (ASP.NET WebForms) resta un sistema a sé: va messo in sicurezza subito (HTTPS/HSTS) e, se si vuole sostituirlo, serve un progetto software dedicato, non una migrazione di CMS.
2. **Nessuna funzione di plugin WordPress viene "convertita" automaticamente.** L'export WordPress (WXR) contiene contenuti, non tema né funzioni: pagine, menu e moduli vanno ricostruiti e verificati.
3. **Il modulo di attivazione contratti non esiste out-of-the-box.** Campi POD/PDR, validazioni, upload documentale, provider di firma OTP/FEQ, integrazione CRM/ERP e conservazione a norma sono da progettare con IT e Compliance.
4. **Dipendenza da fornitore gestito.** Vanno verificati contrattualmente: export di contenuti e dati, portabilità del dominio, SLA, condizioni di recesso, titolarità dei dati e nomina a responsabile del trattamento.
5. **Il benchmark del fornitore non è il nostro.** Servono misurazioni su staging AF prima del go-live.
6. **Costi extra non pubblici.** Il listino copre il sito; attivazione contratti, e-commerce e altri moduli sono a preventivo.

---

## 6. Architettura target proposta

| Componente | Soluzione | Note |
|---|---|---|
| Sito istituzionale, offerte, news | Deep CMS | Collezione "Offerte" con campi prezzo/spread/quota fissa/PDF |
| Moduli lead e preventivo | Moduli Deep CMS | Un modello parametrico per `offerta`, routing per reparto |
| Area documenti/listini | Area riservata Deep CMS | Accesso via link personale; riduce la modulistica cartacea |
| Attivazione contratto online | Modulo custom + provider firma | Progetto separato, integrazione back office |
| Portale bollette/consumi | Sistema esistente (fuori CMS) | HTTPS/HSTS subito; eventuale sostituzione come progetto distinto |
| Cookie/consensi | Nativo Deep CMS | Registro con ricevute e versione informativa |
| Statistiche | Native senza cookie + eventuale GA4 con consenso | Dashboard funnel |
| Dominio/DNS/email | Invariati | Gestione separata dalla migrazione |

---

## 7. Piano di lavoro proposto

| Fase | Attività | Durata indicativa | Deliverable |
|---|---|---|---|
| 0. Discovery | Inventario contenuti/plugin/funzioni, mappa URL, export WXR + media, backup verificato, baseline SEO e PageSpeed | 1–2 settimane | Documento di migrazione + mappa redirect |
| 1. Setup e design system | Configurazione, modello grafico, componenti riusabili | 2–3 settimane | Staging navigabile |
| 2. Contenuti | Ricostruzione pagine, collezione Offerte con prezzi, news, modulistica, area riservata | 2–3 settimane | Parità contenuti + miglioramenti |
| 3. Compliance e qualità | Cookie/registro, informative, schema, `llms.txt`, accessibilità, test mobile | 1–2 settimane | Checklist qualità |
| 4. Go-live | Redirect 301 1:1, verifica sitemap/canonical, DNS, monitoraggio Search Console | 1 settimana | Sito in produzione |
| 5. Attivazione online (parallelo) | Discovery tecnica + sviluppo modulo custom + firma + integrazione | 8–12 settimane | MVP attivazione |

**Condizione di go-live:** nessun cambio DNS senza mappa 301 completa e collaudo; vecchio sito mantenuto consultabile fino alla verifica.

---

## 8. Stima economica (solo voci pubbliche)

| Voce | Importo (IVA esclusa) | Fonte |
|---|---|---|
| Deep CMS Pro — realizzazione | da 1.500 € una tantum | Listino pubblico |
| Deep CMS Pro — gestione | da 150 €/mese | Listino pubblico |
| Deep CMS self-service (alternativa) | 49 €/mese | Listino pubblico |
| Modulo attivazione + integrazioni | **Da preventivare** | Non pubblico |
| Dominio | Separato | Listino pubblico |

Non si quantificano risparmi o ricavi: servono i dati AF (costo attuale di manutenzione, volumi lead, tempi per pratica). Il ritorno andrà misurato con: costo di gestione annuo, tempo medio lead→contratto, quota di pratiche senza data-entry manuale, contratti attivati online.

---

## 9. Confronto con le alternative (sintetico)

| Alternativa | Valutazione per il perimetro AF |
|---|---|
| WordPress.com Business | Hosting/core gestiti, ma i plugin restano: non risolve R2 |
| Squarespace / Wix | Adeguati a vetrine semplici; limiti su strutture custom e portabilità |
| Webflow | Buon controllo grafico; funzioni avanzate come add-on; logica custom esterna |
| Framer | Nessun archivio contatti nel pannello: non copre R4 |
| Shopify | Orientato all'e-commerce: fuori perimetro |
| Headless (Strapi/Sanity/Contentful) | Copre tutto, ma trasforma il sito in un progetto software da mantenere: contraddice l'obiettivo di ridurre il presidio tecnico |
| **Deep CMS** | Copre R1–R8 con un solo fornitore; R9 resta custom come per qualsiasi alternativa |

La scelta non è "Deep CMS è il migliore in assoluto", ma: **per il perimetro e i vincoli di AF Energia, è l'opzione che richiede meno componenti custom e un solo interlocutore**, con l'incognita principale (R9) comune a tutte le piattaforme.

---

## 10. Punti aperti da verificare prima di decidere

1. Esportabilità completa di contenuti e dati e condizioni di recesso (contratto).
2. Fattibilità tecnica e costo del modulo di attivazione (discovery con IT/Compliance).
3. Provider di firma e conservazione documentale conforme ai requisiti ARERA/GDPR.
4. Misurazione Lighthouse/PageSpeed sullo staging AF (non sui benchmark del fornitore).
5. Mappa completa degli URL indicizzati e dei PDF scaricabili prima dei redirect.
6. Piano separato per la messa in sicurezza e l'eventuale sostituzione del portale clienti.

---

## Appendice — Fonti

- `analisi-ui-ux-tecnologica-afenergia.md` (assessment interno, 2/12/2026)
- Deep CMS, [Alternative a WordPress per un sito aziendale](https://www.deep-cms.com/it/blog/alternative-a-wordpress-per-un-sito-aziendale)
- Deep CMS, [Alternativa a WordPress](https://www.deep-cms.com/it/alternativa-wordpress/)
- Deep CMS, [Tecnologia](https://www.deep-cms.com/it/tecnologia/)
- Deep CMS, [Prezzi](https://www.deep-cms.com/it/prezzi/)
- Deep CMS, [Passa da WordPress a Deep CMS](https://www.deep-cms.com/it/blog/passare-da-wordpress-a-deepcms)

*Documento riservato. Le affermazioni sulla piattaforma derivano dalle fonti pubbliche citate; le voci non pubbliche sono indicate come da preventivare o da verificare.*
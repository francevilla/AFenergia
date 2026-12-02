# A.F. Energia S.r.l.
## Il costo di non decidere
### Quanto vale, ogni anno, il digitale che non converte — e perché il momento di intervenire è adesso

**Destinatario:** Amministratore Delegato / Direzione Generale
**Natura del documento:** assessment preliminare riservato. Fotografa il problema e ne quantifica l'ordine di grandezza; **non contiene il piano di soluzione**, che è oggetto della fase successiva.
**Data:** Dicembre 2026
**Base:** analisi tecnica e UX del sito www.afenergia.it (2/12/2026)
**Classificazione:** Riservato

---

## Sintesi per chi ha due minuti

Il sito di AF Energia è il principale venditore dell'azienda che non va mai in ferie, non chiede aumento e lavora 24 ore su 24. Oggi, però, **è un venditore a cui è stato vietato chiudere la vendita**: può presentare le offerte, ma non può far firmare un contratto. Ogni trattativa che parte dal sito deve passare per una telefonata, un modulo e un documento cartaceo.

Questa non è una questione di "immagine". È una perdita economica misurabile che si ripete ogni giorno, e si somma a due rischi che non compaiono in alcun bilancio: un portale clienti che espone credenziali e bollette su tecnologia superata, e una posizione competitiva che si erode ogni volta che un concorrente chiude online un cliente che noi avremmo potuto servire meglio.

Abbiamo verificato 10 criticità tecniche e 7 dimensioni di esperienza utente. Il punteggio complessivo della capacità di conversione del sito è **48/100**. Non è un voto estetico: è la misura di quante opportunità commerciali il sito lascia sul tavolo.

**La domanda che questo documento pone alla Direzione non è "quanto costa sistemarlo". È: "quanto costa continuare a non sistemarlo?"**

---

## Parte I — La lettura imprenditoriale

### 1. Il paradosso di AF Energia

AF Energia ha costruito nel tempo asset che i grandi operatori faticano a replicare: assistenza diretta senza call center, attivazione gratuita, assenza di depositi cauzionali, radicamento nel territorio, una reputazione di solidità (rating Cerved, valutazione ESG) e un impegno sociale riconosciuto. Sono le ragioni per cui un cliente dovrebbe scegliere AF Energia.

Il paradosso è che **questi vantaggi sono quasi invisibili nel momento in cui il cliente decide**. La prima schermata del sito non dice "perché noi"; dice il nome dell'azienda. I prezzi non si vedono: bisogna scaricare un PDF. Le voci dei clienti non ci sono. E quando il cliente è finalmente convinto, il sito non gli permette di fare la cosa più naturale: attivare la fornitura.

Un'azienda che ha investito anni per meritare la fiducia del mercato sta perdendo, all'ultimo metro, i clienti che quella fiducia l'hanno già concessa.

### 2. Il momento della verità: la sera, da uno smartphone

Immaginiamo il cliente tipo. Ha ricevuto una bolletta più alta del solito, cerca "offerta luce e gas" dal divano, alle 21:30. Trova un operatore che gli mostra subito il prezzo e gli permette di attivare in dieci minuti. Trova AF Energia, che gli chiede di scaricare un PDF, compilare un modulo, allegare la bolletta e attendere una telefonata in orario d'ufficio.

Quel cliente non è "perso domani". È perso **in quel momento**, e non lo sapremo mai: non lascia un reclamo, non compila un modulo, semplicemente sceglie un altro. È la forma più costosa di perdita commerciale, perché è invisibile ai report.

Il mercato rende questa dinamica strutturale: nel 2025 il **20,8% dei clienti domestici elettrici** e circa il **18,8% dei clienti gas** ha cambiato fornitore (ARERA, Relazione Annuale 2026). Ogni anno un cliente su cinque è "sul mercato". La domanda è quanti di questi incontri AF Energia vince, e quanti ne perde per attrito.

### 3. La perdita invisibile: perché non la vediamo nei numeri

I sistemi di controllo di gestione non registrano i clienti che non arrivano. Registrano i contratti chiusi, non quelli abbandonati; le bollette emesse, non le visite senza esito. Per questo il costo dell'inazione è pericoloso: **non appare come una voce di costo, ma come una mancata crescita che attribuiamo al mercato**.

Per renderlo visibile serve un modello, non un'opinione. Nella sezione 5 proponiamo tre scenari prudenziali, costruiti su ipotesi esplicite che la Direzione può sostituire con i propri dati in mezz'ora.

### 4. I tre danni che si accumulano

**Danno commerciale (ricorrente).** Ogni mese, una quota di domanda qualificata non si trasforma in contratto per attrito digitale. È un danno che si ripete e si compone: i clienti non acquisiti non generano margine, non portano passaparola, non alimentano la base su cui vendere servizi aggiuntivi.

**Danno operativo (ricorrente).** Ogni contratto acquisito oggi richiede lavoro manuale: lettura della bolletta, data-entry, gestione documentale, inseguimento della firma. È un costo per pratica che un processo digitale ridurrebbe strutturalmente, liberando persone per attività a valore (imprese, condomini, comunità energetiche).

**Danno di rischio (potenziale, non assicurato).** Il portale clienti tratta credenziali, consumi e documenti di pagamento su tecnologia legacy e con link pubblici in HTTP. Un incidente di sicurezza o un rilievo privacy in questo perimetro non costerebbe solo denaro: costerebbe la fiducia, cioè l'asset su cui AF Energia ha costruito la propria differenza.

### 5. Ordine di grandezza: tre scenari

**Metodo.** Non disponiamo dei dati interni (visite, lead, conversioni, margine per cliente). Costruiamo quindi scenari su ipotesi esplicite, usando come riferimento storico pubblico le **20.000 utenze** dichiarate dall'azienda nel 2018 e la crescita di circa **400 utenze/mese** riportata dalla stampa economica locale nello stesso periodo. Sono dati storici: servono solo a dimensionare gli ordini di grandezza, e la Direzione può sostituirli con i valori attuali.

| Scenario | Ipotesi | Lettura |
|---|---|---|
| **Prudente** | 300 visite qualificate/mese; 2% di conversione digitale incrementale potenziale; valore medio 150 €/cliente/anno | ~6 contratti/mese potenziali ≈ **10.800 €/anno** di valore non acquisito |
| **Realistico** | 1.000 visite/mese; 3% di conversione digitale incrementale potenziale; 150 €/cliente/anno | ~30 contratti/mese potenziali ≈ **54.000 €/anno** |
| **Ambizioso** | 2.500 visite/mese; 4% di conversione digitale incrementale potenziale; 180 €/cliente/anno (dual fuel) | ~100 contratti/mese potenziali ≈ **216.000 €/anno** |

**Come leggere questi numeri.** Non sono previsioni: sono il prodotto di ipotesi dichiarate. Il valore informativo sta nel meccanismo: *traffico × conversione potenziale × valore cliente*. La conversione indicata è uno scenario incrementale, non un tasso attribuito al sito né una perdita già dimostrata. La Direzione può validare traffico e valore cliente; la conversione va verificata sui dati di funnel. Sostituendo le ipotesi con i numeri reali, il modello diventa un business case in una riunione.

A questi scenari va aggiunto il **costo operativo per pratica** (minuti di lavoro amministrativo × costo orario × pratiche/anno) e il **rischio non assicurato** di un incidente su un portale che tratta dati di pagamento. Anche senza monetizzare il rischio, il confronto decisivo è tra due costi: quello una tantum dell'intervento e quello ricorrente del non intervento. La fase di verifica serve a rendere entrambi confrontabili con dati aziendali.

### 6. Perché rimandare costa più che agire

Il costo dell'inazione non è lineare: cresce con il tempo per tre ragioni.

1. **Il divario competitivo si allarga.** Ogni mese in cui i concorrenti chiudono online e AF Energia no, la distanza non resta uguale: aumenta, perché i concorrenti accumulano clienti, dati e apprendimento.
2. **Il costo tecnico del rinvio cresce.** Più a lungo si mantiene una pila legacy, più la migrazione diventa complessa e costosa (contenuti, URL, integrazioni, debito).
3. **Il rischio resta scoperto.** Finché il portale clienti resta com'è, l'esposizione non è "rinviata": è attiva, ogni giorno.

---

## Parte II — La sezione discorsiva

### 7. Cosa abbiamo visto (e cosa significa)

Abbiamo percorso il sito come farebbe un cliente, non come farebbe un tecnico. Ecco il racconto di quella visita.

Si arriva sulla home e si viene accolti da un banner per i cookie, poi da finestre promozionali e avvisi che risalgono al 2020 e al 2021. Il primo messaggio commerciale arriva dopo. Il sito parla di "energia per la casa e l'impresa", ma non dice in una frase perché scegliere AF Energia né a che prezzo.

Si clicca su "Scopri l'offerta". La pagina è ricca: fasce orarie, composizione del prezzo, documenti ARERA, condizioni. È il lavoro serio di un'azienda trasparente. Ma per sapere **quanto costa**, bisogna scaricare un PDF. In un mercato in cui il confronto è immediato, chiedere al cliente di aprire un documento è come chiedere a chi entra in negozio di compilare un modulo prima di vedere il prezzo.

Si cercano conferme: cosa dicono gli altri clienti? Non ci sono. C'è una rassegna stampa ferma al 2021, ci sono premi e rating, c'è l'impegno sociale. Sono segnali di solidità, ma non rispondono alla domanda di chi sta per firmare: "ha funzionato per qualcuno come me?".

Si arriva al dunque: "voglio attivare". E qui il sito si ferma. Non esiste un pulsante "Attiva online". Esiste un modulo per chiedere un'offerta, con l'upload della bolletta, e la promessa che qualcuno richiamerà. La modulistica per volture, subentri e recessi è un elenco di PDF da stampare.

Infine, chi è già cliente viene indirizzato a un portale separato, raggiungibile da un link in HTTP, con un'interfaccia di un'altra epoca. Per un'azienda che fa della fiducia il proprio marchio, è il dettaglio più stridente.

**Il senso di questa visita è semplice:** AF Energia ha già fatto la parte difficile — costruire un'offerta credibile e un'azienda affidabile. Sta perdendo la parte facile: permettere al cliente di dire "sì".

---

## Parte III — La sezione tecnica (sintesi)

L'analisi completa è nel documento tecnico allegato. Qui la sintesi decisionale.

### 8. Le criticità per area

| Area | Criticità | Gravità | Effetto sul business |
|---|---|---|---|
| Canale di vendita | Nessuna sottoscrizione online (T2) | **Alta** | Domanda pronta persa; ciclo di vendita lungo |
| Portale clienti | HTTP + ASP.NET WebForms legacy (T1) | **Alta** | Rischio sicurezza/GDPR; fiducia erosa |
| Offerta | Prezzi solo in PDF (T3) | **Alta** | Abbandono in fase di confronto; SEO debole |
| Manutenzione | 8+ form duplicati nel tema (T4) | Media | Costi e lentezza di ogni modifica |
| Esperienza | Popup multipli e datati (T5) | Media | Prima impressione compromessa |
| SEO tecnica | URL incoerenti, sitemap/canonical (T6) | Media-bassa | Dispersione di visibilità |
| AI-readiness | `llms.txt` assente, schema incompleto (T7/T8) | Media-bassa | Assenza dalle risposte AI |
| Performance | Da misurare (T9) | Da verificare | Probabile impatto mobile |
| Fiducia | Nessuna prova sociale commerciale | Alta (UX) | Conversione frenata nel momento decisivo |

### 9. Il punteggio di conversione

La valutazione euristica (metodologia CRO, 7 dimensioni) restituisce **48/100**, con i punteggi più bassi su: prova sociale (3/10), call to action (4/10), frizione (4/10). Le dimensioni "pesanti" (proposta di valore, titoli, CTA) sono quelle che incidono di più: il sito non chiarisce in cinque secondi perché scegliere AF Energia né quale azione compiere.

### 10. Cosa non abbiamo misurato (onestà metodologica)

- Nessun dato analytics, Search Console o CRM: i volumi sono ipotesi di scenario.
- Nessun invio di moduli: il comportamento post-submit non è verificato.
- Core Web Vitals non misurati in questo ambiente: servono strumenti esterni.
- I dati storici 2018 su utenze e crescita servono solo a dimensionare gli scenari.

---

## Parte IV — La proposta

### 11. La direzione di intervento (senza entrare nel come)

Non serve un "restyling". Servono tre movimenti coordinati:

1. **Togliere l'attrito dalla vendita**: portare prezzo e attivazione dove il cliente decide.
2. **Mettere in sicurezza e modernizzare** il perimetro che tratta dati sensibili.
3. **Rendere il marketing autonomo** e misurabile, così che ogni campagna produca dati e non solo traffico.

Il "come" tecnico esiste, è noto e lo padroneggiamo. Ma un piano serio richiede una fase di discovery sui sistemi interni (gestionali, CRM, firma, vincoli ARERA/GDPR) che non può essere improvvisata in un documento preliminare. È esattamente ciò che proponiamo come passo successivo.

### 12. Cosa proponiamo adesso: una fase di verifica, non un salto nel buio

Un lavoro di **due settimane**, a perimetro chiuso, con tre risultati:

1. **Business case validato**: sostituiamo le ipotesi degli scenari con i dati reali (traffico, lead, conversioni, margine, tempi per pratica). Il costo dell'inazione diventa un numero della Direzione.
2. **Piano tecnico di massima**: architettura target, dipendenze dai gestionali, perimetro del portale clienti, opzioni di firma e conservazione.
3. **Roadmap economica**: investimento per fasi, priorità per ritorno, e criteri con cui misurare i risultati a 90 giorni.

Al termine, la Direzione avrà tutti gli elementi per decidere se procedere, con chi e con quale perimetro. **Nessun impegno oltre la fase di verifica.**

### 13. Perché noi

Perché il lavoro preliminare è già stato fatto: l'azienda non parte da una slide commerciale, ma da un assessment verificato, con 10 criticità tecniche e 7 dimensioni UX già documentate. La fase successiva non è "studiare il problema": è trasformare una diagnosi in un piano eseguibile, con la stessa disciplina.

---

## Appendice — Fonti e note

- Assessment tecnico interno: `analisi-ui-ux-tecnologica-afenergia.md` (2/12/2026)
- ARERA, Relazione Annuale 2026 (dati 2025): switching domestico elettrico 20,8%; gas ~18,8% ([ADICU](https://www.adicu.it/2026/07/27/cambio-del-venditore-di-luce-e-gas-nel-mercato-libero-come-evitare-passaggi-impulsivi-offerte-ingannevoli-e-risparmi-soltanto-apparenti/), [Energia Oltre](https://energiaoltre.it/arera-costi-energia-sopra-la-media-ue-nel-2025-in-italia-le-rinnovabili-arretrano-e-cresce-il-gas-4/))
- Dato storico AF Energia: 20.000 utenze e ~400 nuove utenze/mese, 2018 ([Padova24Ore](https://www.padova24ore.it/af-energia-triplica-fatturato-5-anni-si-aggiudica-premio-azienda-eccellente-2018/))
- ARERA, Relazione Annuale 2025: solo il 9,7% dei clienti domestici ha sottoscritto offerte tramite canali digitali ([ARERA 354/2025/I](https://www.arera.it/fileadmin/allegati/docs/25/354-2025-I.pdf))

*Documento riservato. Gli scenari economici sono modelli basati su ipotesi esplicite, non previsioni né dati consuntivi. Tutti i valori interni citati come "ipotesi" vanno sostituiti con i dati aziendali prima di qualsiasi decisione di investimento.*
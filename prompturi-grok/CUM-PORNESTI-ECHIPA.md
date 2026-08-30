# Cum pornești echipa în Grok

Fișierele `.txt` din folderul ăsta sunt prompturile **gata de lipit**, fără
frontmatter YAML. Le generezi din `.claude/agents/*.md` cu:

```
python3 scripts/export-prompturi-grok.py
```

Sursa de adevăr rămâne `.claude/agents/*.md` — acolo editezi. `.txt`-urile
de aici sunt doar export. Dacă schimbi un prompt, rulezi scriptul din nou.

## Pașii

**1. Deschizi 8 chat-uri Grok.** Web search pornit peste tot. WhatsApp conectat
doar la chat-urile 1-7 (dispatcher-ul nu trimite mesaje niciodată).

**2. Chat 0 — dispatcher.** Lipești `chat-0-dispatcher.txt`. Fără CSV. Dispatcher-ul
nu vede stoc, doar rutează.

**3. Chat-urile 1-7 — specialiștii.** În fiecare:
   - lipești `chat-N-....txt`
   - atașezi CSV-ul lui din `date-piese/agent-N-....csv`
   - lipești linia de identitate de mai jos
   - aștepți confirmarea `FAZA 0 GATA pe categoria mea.`

Nu trimiți cereri către un agent înainte de confirmarea FAZA 0. Dacă îl grăbești,
ofertează din titluri neverificate.

**4. Login-uri.** Le faci tu, în browserul tău, înainte de a porni: contul de
PieseAuto.ro și WhatsApp-ul pe numărul firmei. Verifică o dată că sesiunea de
WhatsApp e activă în chat-urile 1-7 înainte să lași un agent să trimită STEP 1 —
altfel raportează „EȘUAT" degeaba.

**5. În lucru.** Cererea nouă o lipești **doar în Chat 0**. Copiezi pachetul de
rutare în chat-ul agentului indicat. Atât. Dacă agentul răspunde
`ÎN AFARA CATEGORIEI`, te întorci la dispatcher cu nota lui — nu o muți tu la
altul după ureche.

## Liniile de identitate

```
Ești Agent 1 — MOTOARE. Inclus: motor, chiuloasă, bloc, volantă, turbină. Exclus: cutie, injector separat, electromotor, caroserie.

Ești Agent 2 — CUTII ȘI TRANSMISIE. Inclus: cutie, convertizor, cardan, planetară. Exclus: motor, punte, electromotor.

Ești Agent 3 — CAROSERIE FAȚĂ. Inclus: față completă, bară față, capotă, far, trager, aripă față. Exclus: haion, uși, bară spate.

Ești Agent 4 — CAROSERIE SPATE / UȘI. Inclus: haion, spate complet, bară spate, portiere, oglinzi, stopuri. Exclus: față, faruri.

Ești Agent 5 — INJECȚIE / ADMISIE / EVACUARE. Inclus: injectoare, rampă, galerie, DPF, EGR. Exclus: motor complet, chiuloasă.

Ești Agent 6 — ELECTRICE ROTATIVE + RĂCIRE. Inclus: electromotor, alternator, compresor AC, radiatoare, intercooler. Exclus: ECU, navigație.

Ești Agent 7 — ELECTRONICĂ / INTERIOR / PUNȚI / REST. Inclus: ECU, module, interior, airbag, centuri, punte, amortizoare, tot ce nu e 1-6. Exclus: ansamblurile clare din 1-6.
```

## Câte rânduri primește fiecare

| Chat | Categorie | Rânduri CSV |
|---|---|---|
| 1 | MOTOARE | 340 |
| 2 | CUTII ȘI TRANSMISIE | 433 |
| 3 | CAROSERIE FAȚĂ / CLIP | 381 |
| 4 | CAROSERIE SPATE, UȘI, OGLINZI | 746 |
| 5 | INJECȚIE, ADMISIE, EVACUARE | 436 |
| 6 | ELECTRICE ROTATIVE + RĂCIRE | 602 |
| 7 | ELECTRONICĂ, INTERIOR, PUNȚI, REST | 2585 |

Agent 7 e coșul de siguranță și are de departe cel mai mult de dus — 2585 de
rânduri. Dacă se împotmolește la FAZA 0, îi spui să lucreze pe loturi
(anunță lotul, termină, rezumat, următorul), așa cum îi zice promptul.

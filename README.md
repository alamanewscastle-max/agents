# Echipa de ofertare PieseAuto.ro — 1 dispatcher + 7 agenți

Orchestrare multi-agent pentru ofertarea automată de piese pe PieseAuto.ro,
pornind de la un CSV de stoc (5.523 rânduri) prea mare pentru un singur agent.

Prompturile se rulează în **Grok** — 8 chat-uri, web search pornit, WhatsApp
conectat la chat-urile 1-7. Vezi `prompturi-grok/CUM-PORNESTI-ECHIPA.md`.

Pentru varianta cu browser condus de agent (login făcut de tine, sesiune
preluată de agent), vezi `SETUP-LOCAL-BROWSER.md`.

## Structură

```
prompturi-grok/
  CUM-PORNESTI-ECHIPA.md                 pașii de pornire + liniile de identitate
  chat-0-dispatcher.txt                  prompturi gata de lipit în Grok (fără frontmatter)
  chat-1-motoare.txt ... chat-7-....txt

.claude/agents/
  dispatcher.md                          sursa de adevăr a prompturilor (+ frontmatter Claude Code)
  agent-1-motoare.md                     MOTOARE
  agent-2-cutii-transmisie.md            CUTII ȘI TRANSMISIE
  agent-3-caroserie-fata.md              CAROSERIE FAȚĂ / CLIP
  agent-4-caroserie-spate-usi.md         CAROSERIE SPATE, UȘI, OGLINZI
  agent-5-injectie-admisie-evacuare.md   INJECȚIE, ADMISIE, EVACUARE
  agent-6-electrice-racire.md            ELECTRICE ROTATIVE + RĂCIRE
  agent-7-electronica-interior-punti.md  ELECTRONICĂ, INTERIOR, PUNȚI, REST (coșul de siguranță)

date-piese/
  agent-1-motoare.csv ... agent-7-electronica-interior-punti.csv
                                          felia de stoc alocată fiecărui agent

scripts/
  split-piese-csv.py                     taie CSV-ul complet în cele 7 felii
  export-prompturi-grok.py               regenerează prompturi-grok/ din .claude/agents/
```

Editezi prompturile în `.claude/agents/*.md`, apoi rulezi
`python3 scripts/export-prompturi-grok.py` ca să reîmprospătezi `.txt`-urile.

## Cum funcționează

1. **Dispatcher** citește o cerere de la un client, extrage marcă/model/an/generație/piesă
   și o rutează la UN agent principal (+ opțional unul secundar dacă cererea combină
   2 familii, ex. motor + cutie).
2. Fiecare **agent specialist** cunoaște o singură categorie și doar felia lui de CSV.
   Rulează o dată FAZA 0 (cercetare tehnică pe felia lui) ca să-și construiască
   memoria, apoi FAZA 1 (decizie + ofertă) pe pachetele primite de la dispatcher.
3. Un agent care primește o cerere din afara categoriei lui răspunde
   „ÎN AFARA CATEGORIEI — înapoi la dispatcher” și se oprește.

## Refacerea feliilor de CSV

`date-piese/*.csv` a fost generat din stocul complet cu:

```
python3 scripts/split-piese-csv.py <cale-catre-stocul-complet.csv> date-piese
```

Clasificarea e pe bază de cuvinte-cheie din titlu (aceleași reguli descrise în
`dispatcher.md`), verificată prioritar pentru a evita coliziunile (ex. "electromotor"
nu trebuie să cadă la categoria MOTOARE doar pentru că String-ul conține "motor").
Orice titlu care nu se potrivește clar cu categoriile 1–6 ajunge la Agent 7
(coșul de siguranță), exact ca în regulile dispatcherului.

Distribuția rezultată (din 5.523 rânduri):

| Agent | Categorie | Rânduri |
|---|---|---|
| 1 | MOTOARE | 340 |
| 2 | CUTII ȘI TRANSMISIE | 433 |
| 3 | CAROSERIE FAȚĂ / CLIP | 381 |
| 4 | CAROSERIE SPATE, UȘI, OGLINZI | 746 |
| 5 | INJECȚIE, ADMISIE, EVACUARE | 436 |
| 6 | ELECTRICE ROTATIVE + RĂCIRE | 602 |
| 7 | ELECTRONICĂ, INTERIOR, PUNȚI, REST | 2585 |

Clasificarea automată e un punct de pornire, nu adevăr absolut — fiecare agent
își verifică și corectează propria felie în FAZA 0.

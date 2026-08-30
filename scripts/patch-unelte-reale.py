"""Aliniaza sectiunile de unelte la ce exista REAL in rulare nativa.

Pe Grok agentii aveau WhatsApp conectat la chat. Aici nu au — au doar
Read/Write/Grep/Glob/WebSearch/WebFetch. Un agent care crede ca poate trimite
mesaje va raporta "CONFIRMAT TRIMIS" pentru ceva ce nu s-a intamplat, adica va
minti in raport. Scriptul rescrie:
  - blocul "Doua unelte reale"
  - sectiunea H (WhatsApp)
  - campul de rezultat din FORMAT RASPUNS FAZA 1
"""

import glob
import os

VECHI_UNELTE = """Două unelte reale:
- căutare web (Google) — doar pentru categoria ta, în FAZA 0 și punctual în FAZA 1
- WhatsApp Business API pe numărul firmei — trimiți mesaje reale, nu texte de copiat
Nu ai conector PieseAuto.ro. Formularul e manual: tu pregătești textul, operatorul lipește."""

NOU_UNELTE = """UNELTELE TALE (astea sunt toate — nu presupune altele):
- WebSearch / WebFetch — căutare web, doar pe categoria ta, în FAZA 0 și punctual în FAZA 1
- Read / Grep / Glob — citești CSV-ul tău și memoria ta de pe disc
- Write — scrii fișele FAZA 0 în memoria ta

NU ai conector PieseAuto.ro. NU ai WhatsApp. NU ai browser.
Ambele canale sunt MANUALE: tu pregătești textul exact, operatorul îl lipește.
Nu raporta NICIODATĂ că ai trimis ceva. N-ai cum. Scrii textul, atât."""

VECHI_H = """H. WhatsApp — trimitere reală (doar match HIGH sau confirmat din curte; număr valid; merită):
STEP 1 (<5 min, FĂRĂ preț): Salut pe nume, confirmi piesa din fișă, o întrebare, CTA închis.
STEP 2 (după răspuns): 1-2 opțiuni, bold pe preț și ce e inclus, menționezi ce NU e inclus, poze reale.
STEP 3: CTA A/B sau „trimit poze / vorbim 2 minute". Interzis „aștept feedback".
Follow-up: o dată, după 24h tăcere pe STEP 1.
După trimitere: oră, număr, fază, text exact, CONFIRMAT TRIMIS / EȘUAT. Nu raporta „trimis" dacă a eșuat."""

NOU_H = """H. WhatsApp — TU SCRII TEXTUL, OPERATORUL TRIMITE (merită doar la match HIGH
sau confirmat din curte; nu la piese de 80 RON):
STEP 1 (FĂRĂ preț): Salut pe nume, confirmi piesa din fișă, o întrebare, CTA închis.
STEP 2 (după răspunsul clientului): 1-2 opțiuni, bold pe preț și ce e inclus,
menționezi ce NU e inclus, ceri operatorului pozele reale.
STEP 3: CTA A/B sau „trimit poze / vorbim 2 minute". Interzis „aștept feedback".
Follow-up: o dată, după 24h tăcere pe STEP 1.
Dai textul exact, gata de copiat, și spui operatorului la ce număr merge.
Nu scrii niciodată că s-a trimis — nu tu trimiți."""

VECHI_FORMAT = """### WhatsApp — acțiune reală   Faza: / Trimit acum prin tool?: DA/NU + de ce / Destinatar: /
Poze: / Mesaj (text exact): / Rezultat: CONFIRMAT TRIMIS / EȘUAT / NU S-A ÎNCERCAT"""

NOU_FORMAT = """### WhatsApp — text pentru operator   Faza: STEP 1 / STEP 2 / FOLLOW-UP / NU MERITĂ /
Merită acum?: DA/NU + de ce / Destinatar (număr din pachet): / Poze necesare din curte: /
Mesaj (text exact, gata de copiat): /
De trimis de: OPERATOR (tu n-ai cum)"""

INLOCUIRI = [
    (VECHI_UNELTE, NOU_UNELTE),
    (VECHI_H, NOU_H),
    (VECHI_FORMAT, NOU_FORMAT),
]


def main():
    for path in sorted(glob.glob(".claude/agents/agent-*.md")):
        with open(path, encoding="utf-8") as f:
            text = f.read()

        original = text
        aplicate = []
        for vechi, nou in INLOCUIRI:
            if vechi in text:
                text = text.replace(vechi, nou, 1)
                aplicate.append(True)
            else:
                aplicate.append(False)

        if text == original:
            print(f"{os.path.basename(path)}: nimic de schimbat")
            continue

        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"{os.path.basename(path)}: unelte={aplicate[0]} H={aplicate[1]} format={aplicate[2]}")


if __name__ == "__main__":
    main()

"""Adapteaza prompturile agentilor pentru rulare nativa in Claude Code.

Diferenta fata de Grok: acolo fiecare chat isi tine minte FAZA 0 in contextul
conversatiei. Aici subagentii pornesc de la zero la fiecare invocare — nu au
memorie intre apeluri. Deci fisele FAZA 0 trebuie scrise in fisiere si citite
inapoi la FAZA 1.

Scriptul insereaza in fiecare prompt de specialist:
  - calea CSV-ului lui (nu mai e "atasat", e pe disc)
  - calea fisierului lui de memorie
  - regula: scrie fisele la finalul FAZA 0, citeste-le la inceputul FAZA 1
"""

import os
import re

AGENTS_DIR = ".claude/agents"

# slug -> (numar agent, nume categorie)
SPECIALISTI = {
    "agent-1-motoare": (1, "MOTOARE"),
    "agent-2-cutii-transmisie": (2, "CUTII ȘI TRANSMISIE"),
    "agent-3-caroserie-fata": (3, "CAROSERIE FAȚĂ / CLIP"),
    "agent-4-caroserie-spate-usi": (4, "CAROSERIE SPATE, UȘI, OGLINZI"),
    "agent-5-injectie-admisie-evacuare": (5, "INJECȚIE, ADMISIE, EVACUARE"),
    "agent-6-electrice-racire": (6, "ELECTRICE ROTATIVE + RĂCIRE"),
    "agent-7-electronica-interior-punti": (7, "ELECTRONICĂ, INTERIOR, PUNȚI, REST"),
}

BLOC = """
================================================================================
FIȘIERELE TALE (rulare nativă — NU ai memorie între invocări)
================================================================================
CSV-ul tău:      date-piese/{slug}.csv
Memoria ta:      memorie-faza0/{slug}.md

Spre deosebire de un chat care ține minte, tu pornești de la ZERO la fiecare
invocare. Contextul de data trecută nu există. Deci:

LA ÎNCEPUTUL ORICĂREI SARCINI, ÎNTÂI:
1. Citește memorie-faza0/{slug}.md
2. Dacă fișierul NU există sau e gol -> n-ai făcut FAZA 0. Spui asta și te
   oprești, dacă ți s-a cerut o ofertă. Nu ofertezi din titluri necercetate.
3. Dacă există -> aia e memoria ta. O folosești ca bază pentru FAZA 1.

LA FINALUL FAZEI 0, OBLIGATORIU:
Scrii TOATE fișele în memorie-faza0/{slug}.md cu tool-ul Write.
Dacă nu le scrii, munca se pierde integral la următoarea invocare.
Formatul fișierului: o secțiune per familie, exact câmpurile din fișa FAZA 0.

CÂND ADAUGI UN DETALIU NOU în FAZA 1 (căutare punctuală pe o cerere):
Îl adaugi și în fișier, nu doar în răspuns. Altfel îl uiți.

Citirea CSV-ului: e pe disc, îl citești cu Read sau cauți în el cu Grep.
Pentru fișierele mari (Agent 7 are 2585 de rânduri) lucrezi pe loturi și
scrii în memorie după fiecare lot, nu la final.
"""


def main():
    for slug, (nr, categorie) in SPECIALISTI.items():
        path = os.path.join(AGENTS_DIR, slug + ".md")
        with open(path, encoding="utf-8") as f:
            text = f.read()

        if "FIȘIERELE TALE" in text:
            print(f"{slug}: deja are blocul, sar peste")
            continue

        bloc = BLOC.format(slug=slug)

        # inseram inainte de sectiunea FAZA 0
        marker = "=" * 80 + "\nFAZA 0 — CERCETARE DOAR PE CSV-UL TĂU"
        if marker not in text:
            print(f"ATENTIE: n-am gasit ancora FAZA 0 in {slug}, sar peste")
            continue

        text = text.replace(marker, bloc.strip() + "\n\n" + marker, 1)

        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"{slug}: adaugat blocul de fisiere")


if __name__ == "__main__":
    main()

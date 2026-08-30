import csv
import re
import sys
import unicodedata
from collections import defaultdict

SRC = sys.argv[1] if len(sys.argv) > 1 else "piese.csv"
OUT_DIR = sys.argv[2] if len(sys.argv) > 2 else "date-piese"

def fold(s):
    s = s.lower()
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s

# (agent_id, agent_key, [keyword patterns]) — checked in this order, first match wins.
# Patterns are matched as whole-word / substring on the diacritic-folded, lowercased title.
RULES = [
    # Explicit overrides — most specific bigrams that would otherwise be
    # shadowed by a broader keyword further down (checked first).
    (7, "electronica-interior-punti", [r"\bcadru motor\b", r"\bjug motor\b"]),
    (4, "caroserie-spate-usi", [r"\bcapot[aă] portbagaj"]),

    # Agent 5 — injectie/admisie/evacuare (checked before Agent 1's generic "motor")
    (5, "injectie-admisie-evacuare", [
        r"\binjec",  # injector, injectoare, injectie
        r"\bgalerie", r"\badmisie\b", r"\bevacuare\b", r"\bdpf\b", r"\begr\b",
        r"\bcatalizator", r"\bfiltru particule", r"\br[aă]citor de gaze",
    ]),

    # Agent 6 — electrice rotative + racire (checked before Agent 2's "cutie" and
    # Agent 1's "motor", since "electromotor" contains "motor" and "kit radiatoare"
    # titles often also mention the gearbox they fit).
    (6, "electrice-racire", [
        r"\belectromotor", r"\balternator", r"\bstarter\b", r"\bcompresor",
        r"\bradiat", r"\bintercooler", r"\belectroventilator", r"\bventilator",
        r"\btermoflot",
    ]),

    # Agent 2 — cutii si transmisie
    (2, "cutii-transmisie", [
        r"\bcutie de vitez", r"\bcutie vitez", r"\bcutie automat", r"\bcutie manual",
        r"\bcutie\b", r"\bvitez[ea]\b", r"\bconvertizor", r"\bcardan\b",
        r"\bplanetar[ăa]?\b", r"\bdiferen[tț]ial", r"\bdsg\b", r"\b[68]hp\b",
        r"\bf40\b", r"\btimonerie",
    ]),

    # Agent 3 — caroserie fata / clip
    (3, "caroserie-fata", [
        r"\bfa[tț][aă] complet[aă]", r"\bclip fa[tț][aă]", r"\bbar[aă] fa[tț][aă]",
        r"\bcapot[aă]\b", r"\bfar\b", r"\bfaruri\b", r"\btrager\b",
        r"\barip[aă] fa[tț][aă]", r"\bgril[aă]", r"\bproiector",
    ]),

    # Agent 4 — caroserie spate, usi, oglinzi
    (4, "caroserie-spate-usi", [
        r"\bhaion\b", r"\bspate complet", r"\bbar[aă] spate", r"\bportier[aă]?",
        r"\bu[sș][aă]\b", r"\bu[sș]i\b", r"\boglind[aă]", r"\bstop(uri)?\b",
        r"\bprag(uri)?\b", r"\bbandou",
    ]),

    # Agent 7 — restul explicit keywords (ecu/module/interior/punti etc.)
    (7, "electronica-interior-punti", [
        r"\becu\b", r"\bcalculator\b", r"\bmodul\b", r"\bnaviga[tț]ie",
        r"\bdisplay\b", r"\bairbag", r"\bcentur", r"\bvolan\b",
        r"\binterior\b", r"\bplan[sș][aă] bord", r"\bpunte\b", r"\bamortizor",
        r"\bbascul[aă]", r"\bbra[tț]\b", r"\barc\b", r"\bclimatronic",
        r"\bceas(uri)? bord",
    ]),

    # Agent 1 — motoare (broad "motor" checked LAST so it never shadows the above)
    (1, "motoare", [
        r"\bmotor complet", r"\bmotor\b", r"\bchiulas[aă]?", r"\bchiuloas[aă]",
        r"\bbloc motor", r"\bvolant[aă]", r"\bturbin[aă]", r"\bturbo\b",
        r"\bkit distrib", r"\bpompa? ulei motor", r"\bcapac motor",
    ]),
]

AGENT_NAMES = {
    1: "MOTOARE",
    2: "CUTII SI TRANSMISIE",
    3: "CAROSERIE FATA / CLIP",
    4: "CAROSERIE SPATE, USI, OGLINZI",
    5: "INJECTIE, ADMISIE, EVACUARE",
    6: "ELECTRICE ROTATIVE + RACIRE",
    7: "ELECTRONICA, INTERIOR, PUNTI, REST",
}

def classify(title):
    t = fold(title)
    for agent_id, _, patterns in RULES:
        for pat in patterns:
            if re.search(pat, t):
                return agent_id
    return 7  # catch-all

def main():
    with open(SRC, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = list(reader)

    title_idx = header.index("Titlu")

    buckets = defaultdict(list)
    for row in rows:
        title = row[title_idx] if len(row) > title_idx else ""
        agent_id = classify(title)
        buckets[agent_id].append(row)

    import os
    os.makedirs(OUT_DIR, exist_ok=True)

    slug_by_agent = {1: "agent-1-motoare", 2: "agent-2-cutii-transmisie",
                      3: "agent-3-caroserie-fata", 4: "agent-4-caroserie-spate-usi",
                      5: "agent-5-injectie-admisie-evacuare", 6: "agent-6-electrice-racire",
                      7: "agent-7-electronica-interior-punti"}

    print(f"Total randuri: {len(rows)}")
    for agent_id in range(1, 8):
        rows_for_agent = buckets.get(agent_id, [])
        out_path = f"{OUT_DIR}/{slug_by_agent[agent_id]}.csv"
        with open(out_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(rows_for_agent)
        print(f"Agent {agent_id} ({AGENT_NAMES[agent_id]}): {len(rows_for_agent)} randuri -> {out_path}")

if __name__ == "__main__":
    main()

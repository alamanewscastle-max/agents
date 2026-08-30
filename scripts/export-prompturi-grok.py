"""Exporta prompturile din .claude/agents/*.md in forma gata de lipit in Grok.

Fisierele din .claude/agents/ au frontmatter YAML (name/description/tools/model),
necesar pentru Claude Code dar inutil — si derutant — cand lipesti promptul intr-un
chat Grok. Scriptul scoate frontmatter-ul si scrie .txt curat in prompturi-grok/.
"""

import os
import re

SRC_DIR = ".claude/agents"
OUT_DIR = "prompturi-grok"

# numele fisierului sursa -> numele fisierului de iesire (prefixat cu nr. chat-ului)
MAPPING = {
    "dispatcher.md": "chat-0-dispatcher.txt",
    "agent-1-motoare.md": "chat-1-motoare.txt",
    "agent-2-cutii-transmisie.md": "chat-2-cutii-transmisie.txt",
    "agent-3-caroserie-fata.md": "chat-3-caroserie-fata.txt",
    "agent-4-caroserie-spate-usi.md": "chat-4-caroserie-spate-usi.txt",
    "agent-5-injectie-admisie-evacuare.md": "chat-5-injectie-admisie-evacuare.txt",
    "agent-6-electrice-racire.md": "chat-6-electrice-racire.txt",
    "agent-7-electronica-interior-punti.md": "chat-7-electronica-interior-punti.txt",
}

FRONTMATTER = re.compile(r"\A---\n.*?\n---\n\s*", re.DOTALL)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for src_name, out_name in MAPPING.items():
        src_path = os.path.join(SRC_DIR, src_name)
        with open(src_path, encoding="utf-8") as f:
            text = f.read()

        stripped = FRONTMATTER.sub("", text)
        if stripped == text:
            print(f"ATENTIE: n-am gasit frontmatter in {src_name}")

        out_path = os.path.join(OUT_DIR, out_name)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(stripped)
        print(f"{src_name} -> {out_path} ({len(stripped.splitlines())} randuri)")


if __name__ == "__main__":
    main()

# Setup local — Claude Code + browser pe ecranul tău

Scopul: browserul se deschide **pe ecranul tău**, te loghezi **tu cu mâna ta** pe
PieseAuto.ro și pe WhatsApp Web, iar agentul preia sesiunea deja autentificată.

Tiparul care contează: **agentul primește sesiunea, nu parola.** Nu-i dai
niciodată credențiale în chat — nici mie, nici lui Grok, nici altcuiva. Te loghezi
tu, o dată, iar profilul de browser ține sesiunea mai departe.

## Ce-ți trebuie

- Node.js instalat (pentru `npx`)
- Claude Code CLI instalat local: `npm install -g @anthropic-ai/claude-code`
- Repo-ul ăsta clonat pe calculatorul tău

## Pașii

**1. Clonezi și intri în repo.**

```
git clone https://github.com/alamanewscastle-max/agents
cd agents
```

**2. Pornești Claude Code din folderul repo-ului.**

```
claude
```

`.mcp.json` din rădăcină e citit automat. Claude Code o să te întrebe dacă
aprobi serverul MCP `playwright` — accepți.

**3. Verifici că s-a încărcat.** În Claude Code:

```
/mcp
```

Trebuie să vezi `playwright` conectat. Dacă nu apare, vezi secțiunea de mai jos.

**4. Te loghezi tu, o singură dată.** Îi ceri agentului să deschidă pagina:

```
Deschide https://www.pieseauto.ro și lasă-mă să mă loghez.
```

Se deschide o fereastră de browser pe ecranul tău. **Tu** tastezi userul și parola,
acolo, direct. Agentul nu le vede. La fel pentru `https://web.whatsapp.com` —
scanezi codul QR cu telefonul firmei.

**5. Sesiunea rămâne.** Login-urile se salvează în `./.browser-profile/`, deci la
următoarea rulare ești deja logat. Nu mai repeți pasul 4.

## ATENȚIE la `.browser-profile/`

Folderul ăla conține **cookie-urile sesiunilor logate**. Cine îl are, e logat ca
voi pe PieseAuto.ro și pe WhatsApp. E deja în `.gitignore` — lasă-l acolo.
Nu-l urca în git, nu-l trimite pe mail, nu-l pune în arhive.

Dacă bănuiești că a scăpat undeva: șterge folderul, schimbă parola de PieseAuto.ro
și dă „Log out from all devices" în WhatsApp de pe telefon.

## Agenții și tool-urile de browser

Cei 7 specialiști + dispatcher au în frontmatter o listă fixă de tool-uri:

```
tools: Read, Write, Grep, Glob, WebSearch, WebFetch
```

Un subagent cu listă explicită **primește doar acele tool-uri**. Ca să poată
folosi browserul, ori adaugi tool-urile MCP în listă, ori ștergi rândul `tools:`
complet (atunci moștenește tot ce are sesiunea, inclusiv Playwright).

Ștergerea rândului `tools:` **nu afectează Grok** — exportul din
`prompturi-grok/` scoate oricum tot frontmatter-ul.

Întrebarea de design, înainte să schimbi ceva: chiar vrei ca toți 7 să conducă
browserul? O variantă mai curată e ca specialiștii să rămână cum sunt (produc
textul ofertei) și să existe **un singur agent „operator"** care ia blocul
„Formular PieseAuto (manual)" și îl completează pe site. Așa păstrezi separarea
din arhitectura ta și ai un singur loc unde se poate greși pe bune.

## Dacă nu merge

**`playwright` nu apare la `/mcp`** — verifică `npx @playwright/mcp@latest --help`
direct în terminal. Dacă `npx` nu găsește pachetul, ai o problemă de Node/rețea,
nu de Claude Code.

**Flag-uri diferite** — `--user-data-dir` e ce dă profilul persistent. Dacă
versiunea curentă a schimbat numele flag-ului, `--help` îți spune varianta bună;
ajustezi în `.mcp.json`.

**Browserul pornește headless (nu-l vezi)** — atunci nu te poți loga. Caută în
`--help` opțiunea de headed/vizibil și adaug-o în `args`.

## Realitate, ca să n-ai surprize

- Nimic din setup-ul ăsta n-a fost testat de mine — n-am browser în sesiunea
  cloud unde am scris configurația. E scris după documentația publică.
- Automatizarea WhatsApp Web încalcă termenii Meta și duce frecvent la ban pe
  numărul folosit. Pentru numărul comercial al firmei, ruta corectă rămâne
  **WhatsApp Business API (Meta Cloud API)** — token, fără browser. WhatsApp Web
  e ok pentru probe, nu pentru producție pe numărul principal.
- Pentru PieseAuto.ro merită întâi întrebat dacă au API de dealer. Un API e
  stabil; automatizarea prin browser se strică la fiecare schimbare de layout.

# Echipa de ofertare PieseAuto.ro

Parc de dezmembrări. 5.523 de piese în stoc, împărțite pe 7 agenți specializați
plus un dispatcher care rutează cererile.

## Cum se lucrează aici

Agenții sunt subagenți Claude Code, în `.claude/agents/`. Se cheamă cu Agent tool,
după nume: `dispatcher`, `agent-1-motoare`, ... `agent-7-electronica-interior-punti`.

**Fiecare agent pornește de la ZERO la fiecare invocare.** Nu au memorie între
apeluri. De-aia fișele FAZA 0 se scriu în `memorie-faza0/<slug>.md` și se citesc
înapoi la fiecare pornire. Fără fișier = fără memorie = agentul nu are voie să
ofertreze.

## Fluxul pe o cerere

1. Cererea de la client se dă întâi la `dispatcher`. El extrage marcă/model/an/
   piesă și spune la ce agent merge (uneori doi, dacă sunt 2 familii).
2. Pachetul de rutare se dă agentului indicat.
3. Agentul citește memoria lui, decide (IGNORĂ / MAI TÂRZIU / PUNE ÎNTREBARE /
   OFERTEAZĂ / ÎN AFARA CATEGORIEI) și, dacă ofertează, scoate blocul
   „Formular PieseAuto (manual)".
4. **Operatorul** lipește blocul în formularul de pe PieseAuto.ro. Pasul ăsta e
   manual din construcție.

Dacă un agent răspunde `ÎN AFARA CATEGORIEI`, se întoarce la dispatcher cu nota
lui — nu se mută cererea la alt agent după ureche.

## FAZA 0 (o singură dată per agent)

Înainte de prima cerere, fiecare agent trebuie să-și facă cercetarea pe felia lui
de CSV și să scrie fișele. Se cheamă cu ceva de genul:

> Rulează FAZA 0 pe `date-piese/agent-1-motoare.csv` și scrie fișele în
> `memorie-faza0/agent-1-motoare.md`.

Agent 7 are 2585 de rânduri — de departe cel mai mult. Se lucrează pe loturi, cu
scriere în memorie după fiecare lot, nu la final.

## Ce NU au agenții

Nu au conector PieseAuto.ro, nu au WhatsApp, nu au browser. Tot ce ține de trimis
mesaje sau completat formulare e text pregătit pentru operator. Un agent nu are
voie să raporteze că a trimis ceva.

## Structura

```
.claude/agents/     definițiile agenților (sursa de adevăr)
date-piese/         felia de stoc a fiecărui agent (CSV)
memorie-faza0/      fișele tehnice scrise de agenți; gol la început
scripts/            split CSV, patch-uri de prompt, export Grok (vechi)
prompturi-grok/     export pentru rulare în Grok — istoric, nu se mai folosește
```

## Reguli comerciale care nu se negociază

Prețul de vânzare e cel din CSV, în RON, cu TVA. Nu se schimbă, nu se dă discount
fără acordul operatorului. Nu se inventează OEM, km, culoare, an sursă,
compatibilitate sau ID de anunț. La airbag/centuri/calculator airbag se merge
conservator.

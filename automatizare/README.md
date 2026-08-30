# Automatizare — pieseauto.ro + WhatsApp Web

Rulează pe calculatorul firmei, pornit non-stop.

## De ce pas cu pas

Codul ăsta a fost scris dintr-un mediu care **nu are acces la pieseauto.ro**
(rețeaua e blocată acolo, verificat). Nu știu cum arată HTML-ul paginii de
cereri, cum se numesc câmpurile, unde e butonul de ofertă.

Deci nu ghicim. Fiecare pas se verifică la voi înainte să-l construim pe
următorul. Altfel scriem sute de linii pe presupuneri și nu merge nimic.

| Pas | Ce face | Stare |
|---|---|---|
| 1 | Te loghezi tu, o dată; sesiunea se salvează | scris, **de testat** |
| 2 | Deschide pagina de cereri, salvează HTML-ul | scris, **de testat** |
| 3 | Extrage cererile (marcă, model, piesă, telefon) | după pasul 2 |
| 4 | Cheamă agenții, produce oferta | după pasul 3 |
| 5 | Postează oferta pe portal | după pasul 4 |
| 6 | Trimite pe WhatsApp Web | după pasul 5 |
| 7 | Buclă non-stop + evidența cererilor procesate | la final |

## Instalare

```
npm install playwright
npx playwright install chromium
```

## Pasul 1 — login (o singură dată)

```
node automatizare/1-login.js
```

Se deschide un browser. **Tu** te loghezi pe pieseauto.ro și **tu** scanezi
QR-ul pe WhatsApp Web. Parola nu trece prin cod niciodată.

Sesiunile se salvează în `sesiune/`. La pașii următori ești deja logat.

## Pasul 2 — vedem ce e pe pagină

```
node automatizare/2-vezi-cereri.js
```

Salvează `automatizare/debug/cereri.html` și `cereri.png`.
**Trimite-mi fișierele alea** și scriu extractorul cu selectorii corecți.

Dacă scrie că nu ești logat, rulezi din nou pasul 1.

## `sesiune/` — atenție

Folderul conține sesiunile logate: PieseAuto.ro și WhatsApp. Cine îl are,
e logat ca voi. E în `.gitignore`. Nu-l urcați nicăieri.

Dacă scapă: ștergeți folderul, schimbați parola de PieseAuto și dați
„Log out from all devices" în WhatsApp de pe telefon.

## Riscuri, o singură dată

**WhatsApp Web automatizat încalcă termenii Meta.** Numărul poate fi banat —
e cel mai frecvent rezultat la volume mari. Ține ritmul uman (pauze între
mesaje, nu zeci pe minut) și ai un plan B pentru numărul principal.

**Automatizarea prin browser e fragilă.** Se strică la orice schimbare de
layout pe pieseauto.ro. Nu e „o dată și gata" — cere întreținere.

**Ofertele sunt angajante comercial.** Recomandarea mea: primele 2 săptămâni
cu confirmare de la operator înainte de trimitere. Vezi cât de des greșește,
apoi scoți confirmarea dacă e curat.

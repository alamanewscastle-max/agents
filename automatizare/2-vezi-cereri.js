/*
 * PASUL 2 — citeste pagina de cereri si SALVEAZA HTML-ul.
 *
 * Nu stiu cum arata HTML-ul de pe pieseauto.ro — nu am acces la site de unde
 * am scris codul asta. Deci pasul 2 nu incearca sa ghiceasca selectorii.
 * Deschide pagina cu sesiunea ta si salveaza ce vede, ca sa ne uitam impreuna
 * si sa scriem selectorii CORECT, o data.
 *
 * Rulezi:  node automatizare/2-vezi-cereri.js
 *
 * Rezultat: automatizare/debug/cereri.html + cereri.png
 * Trimite-mi textul din cereri.html si scriu extractorul.
 */

const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const PROFIL = path.join(__dirname, '..', 'sesiune');
const DEBUG = path.join(__dirname, 'debug');

const URL_CERERI =
  'https://www.pieseauto.ro/cereri-piese-auto/pagina-1?stare=0&nl=3&active=0&subscription=1';

(async () => {
  fs.mkdirSync(DEBUG, { recursive: true });

  const ctx = await chromium.launchPersistentContext(PROFIL, {
    headless: false,
    viewport: { width: 1400, height: 950 },
  });
  const pagina = ctx.pages()[0] || (await ctx.newPage());

  console.log('Deschid pagina de cereri...');
  await pagina.goto(URL_CERERI, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await pagina.waitForTimeout(5000);

  const titlu = await pagina.title();
  const url = pagina.url();
  console.log('Titlu :', titlu);
  console.log('URL   :', url);

  // daca sesiunea a expirat, ajungem pe pagina de login
  const pareLogin = /login|autentificare|conectare/i.test(url + ' ' + titlu);
  if (pareLogin) {
    console.log('\n!!! Pare ca NU esti logat — sesiunea a expirat.');
    console.log('    Ruleaza din nou: node automatizare/1-login.js');
  }

  const html = await pagina.content();
  fs.writeFileSync(path.join(DEBUG, 'cereri.html'), html, 'utf-8');
  await pagina.screenshot({ path: path.join(DEBUG, 'cereri.png'), fullPage: true });

  // incercam sa ghicim unde sunt cererile, doar ca sa avem un punct de plecare
  const candidati = await pagina.evaluate(() => {
    const out = [];
    const seen = new Set();
    document.querySelectorAll('a[href]').forEach((a) => {
      const href = a.getAttribute('href') || '';
      if (/cerere|cereri|request/i.test(href) && !seen.has(href)) {
        seen.add(href);
        out.push({ href, text: (a.innerText || '').trim().slice(0, 120) });
      }
    });
    return out.slice(0, 40);
  });

  console.log('\nLinkuri care par a fi cereri:', candidati.length);
  candidati.slice(0, 15).forEach((c) => console.log('  -', c.text, '=>', c.href));

  console.log('\nSalvat in automatizare/debug/');
  console.log('Trimite-mi cereri.html (sau o parte din el) ca sa scriu extractorul.');

  await ctx.close();
})();

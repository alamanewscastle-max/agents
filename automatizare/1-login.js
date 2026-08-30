/*
 * PASUL 1 — te loghezi TU, o singura data.
 *
 * Deschide un browser vizibil, te lasa sa te loghezi cu mana ta pe pieseauto.ro
 * si sa scanezi codul QR pe WhatsApp Web. Sesiunile raman salvate in
 * ./sesiune/ si sunt refolosite de toti pasii urmatori.
 *
 * Parola nu trece niciodata prin cod. O tastezi tu, in browser.
 *
 * Rulezi:  node automatizare/1-login.js
 */

const { chromium } = require('playwright');
const path = require('path');
const readline = require('readline');

const PROFIL = path.join(__dirname, '..', 'sesiune');

function asteaptaEnter(mesaj) {
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
  return new Promise((resolve) => rl.question(mesaj, () => { rl.close(); resolve(); }));
}

(async () => {
  console.log('Deschid browserul. Profilul se salveaza in:', PROFIL);

  const ctx = await chromium.launchPersistentContext(PROFIL, {
    headless: false,               // trebuie sa-l vezi ca sa te loghezi
    viewport: { width: 1400, height: 950 },
    args: ['--start-maximized'],
  });

  const pagina = ctx.pages()[0] || (await ctx.newPage());

  // --- PieseAuto.ro ---
  await pagina.goto('https://www.pieseauto.ro', { waitUntil: 'domcontentloaded' });
  console.log('\n>>> Logheaza-te pe PieseAuto.ro in fereastra deschisa.');
  await asteaptaEnter('    Cand esti logat, apasa ENTER aici... ');

  // --- WhatsApp Web ---
  const wa = await ctx.newPage();
  await wa.goto('https://web.whatsapp.com', { waitUntil: 'domcontentloaded' });
  console.log('\n>>> Scaneaza codul QR cu telefonul firmei.');
  await asteaptaEnter('    Cand vezi lista de conversatii, apasa ENTER aici... ');

  console.log('\nGata. Sesiunile sunt salvate in ./sesiune/');
  console.log('ATENTIE: folderul ala contine sesiunile logate. Nu-l urca in git,');
  console.log('nu-l copia pe stick, nu-l trimite nimanui. E deja in .gitignore.');

  await ctx.close();
})();

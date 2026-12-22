import { API } from './src/config.js';
import { predire } from './src/service.js';

const benali = {
  montant: 1800,
  anciennete: 30,
  freq_24h: 4,
  nuit: 1
};

async function essayer(nom, api, transaction, delaiMs = 8000) {
  const debut = Date.now();

  try {
    const p = await predire(api, transaction, delaiMs);
    console.log(`${nom} -> fraude=${p.fraude} probabilite=${p.probabilite}`);
  } catch (e) {
    console.log(`${nom} -> ${e.message}`);
  }

  console.log(`Duree: ${Date.now() - debut} ms`);
}

await essayer('1. Benali', API, benali);
await essayer('2. Montant -5', API, {...benali, montant: -5});
await essayer('3. Mauvaise cle', {...API, cle: 'cle-perdue'}, benali);
await essayer('4. API arretee', {...API, url: 'http://localhost:8999'}, benali);
await essayer('5. API muette', {...API, url: 'http://127.0.0.1:8998'}, benali, 3000);

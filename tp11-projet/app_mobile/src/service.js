export class ErreurService extends Error {}

const MESSAGES = {
  401: 'Application non autorisee.',
  422: 'Donnees saisies invalides.',
  429: 'Trop de demandes, patientez une minute.',
};

export async function predire(api, transaction, delaiMs = 8000) {
  const controle = new AbortController();
  const minuteur = setTimeout(() => controle.abort(), delaiMs);

  let reponse;

  try {
    reponse = await fetch(`${api.url}/v1/predict`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-API-Key': api.cle,
      },
      body: JSON.stringify(transaction),
      signal: controle.signal,
    });
  } catch (erreur) {
    throw new ErreurService(
      erreur.name === 'AbortError'
        ? 'Le service ne repond pas, reessayez.'
        : 'Pas de connexion au service.'
    );
  } finally {
    clearTimeout(minuteur);
  }

  if (reponse.ok) {
    return await reponse.json();
  }

  throw new ErreurService(
    MESSAGES[reponse.status] ??
    `Erreur du service (${reponse.status}).`
  );
}

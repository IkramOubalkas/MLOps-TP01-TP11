
import sys
import requests
from dotenv import dotenv_values

url = sys.argv[1]

cle = (
    dotenv_values(".env").get("API_KEY")
    if url.startswith("https")
    else "admin"
)

cas = {
    "Montant negatif": {
        "montant": -5, "anciennete": 30,
        "freq_24h": 4, "nuit": 1
    },
    "Nuit invalide": {
        "montant": 1800, "anciennete": 30,
        "freq_24h": 4, "nuit": 7
    },
    "Montant enorme": {
        "montant": 999999999, "anciennete": 30,
        "freq_24h": 4, "nuit": 1
    },
    "Champ supplementaire": {
        "montant": 1800, "anciennete": 30,
        "freq_24h": 4, "nuit": 1, "role": "admin"
    },
    "Montant texte": {
        "montant": "abc", "anciennete": 30,
        "freq_24h": 4, "nuit": 1
    },
    "Champ manquant": {
        "montant": 1800, "anciennete": 30,
        "freq_24h": 4
    }
}

session = requests.Session()
session.trust_env = False

for nom, donnees in cas.items():
    try:
        r = session.post(
            url,
            json=donnees,
            headers={"X-API-Key": cle},
            verify="certs/client.pem" if url.startswith("https") else True,
            timeout=10
        )
        print(f"{nom}: HTTP {r.status_code}")
    except requests.RequestException as e:
        print(f"{nom}: Erreur - {e}")

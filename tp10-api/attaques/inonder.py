
import sys
from collections import Counter

import requests
from dotenv import dotenv_values

URL = sys.argv[1]
CLE = (
    dotenv_values(".env").get("API_KEY")
    if URL.startswith("https")
    else "admin"
)

TRANSACTION = {
    "montant": 1800,
    "anciennete": 30,
    "freq_24h": 4,
    "nuit": 1,
}

session = requests.Session()
session.trust_env = False

resultats = Counter()

for i in range(100):
    try:
        response = session.post(
            URL,
            json=TRANSACTION,
            headers={"X-API-Key": CLE},
            verify="certs/client.pem" if URL.startswith("https") else True,
            timeout=10,
        )

        resultats[response.status_code] += 1

    except requests.RequestException as erreur:
        print("Erreur de connexion:", erreur)
        break

    if (i + 1) % 20 == 0:
        print(f"{i + 1}/100 requetes envoyees")

print("\nRESULTATS")
for code, nombre in sorted(resultats.items()):
    print(f"HTTP {code}: {nombre} requetes")

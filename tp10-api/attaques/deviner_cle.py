
import sys
import requests

url = sys.argv[1]

cles = [
    "123456",
    "password",
    "secret",
    "test",
    "1234",
    "api",
    "apikey",
    "root",
    "guest",
    "administrator",
    "admin",
    "demo",
    "test123",
    "password123",
]

transaction = {
    "montant": 1800,
    "anciennete": 30,
    "freq_24h": 4,
    "nuit": 1
}

verification = "certs/client.pem" if url.startswith("https") else True

for numero, cle in enumerate(cles, start=1):
    try:
        r = requests.post(
            url,
            json=transaction,
            headers={"X-API-Key": cle},
            verify=verification,
            timeout=10
        )

        print(f"Tentative {numero}: HTTP {r.status_code}")

        if r.status_code == 200:
            print("Une cle faible a ete acceptee.")
            break

        if r.status_code == 429:
            print("Limite de requetes atteinte.")
            break

    except requests.RequestException as erreur:
        print(f"Erreur de connexion: {erreur}")
        break
else:
    print("Aucune cle testee n'a fonctionne.")

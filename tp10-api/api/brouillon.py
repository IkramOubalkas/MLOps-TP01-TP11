
import joblib
import pandas as pd
from fastapi import FastAPI, Header, HTTPException

app = FastAPI(title="API Fraude - Brouillon Vulnerable")

modele = joblib.load("models/model.pkl")

# Cle faible pour la demonstration uniquement
API_KEY = "admin"


@app.get("/health")
def health():
    return {"statut": "ok"}


@app.post("/v1/predict")
def predict(
    donnees: dict,
    x_api_key: str | None = Header(default=None)
):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Cle invalide")

    # Aucune validation des donnees
    print("Cle recue:", x_api_key)
    print("Transaction recue:", donnees)

    X = pd.DataFrame([donnees])
    probabilite = float(modele.predict_proba(X)[0, 1])

    return {
        "fraude": probabilite >= 0.5,
        "probabilite": round(probabilite, 4)
    }

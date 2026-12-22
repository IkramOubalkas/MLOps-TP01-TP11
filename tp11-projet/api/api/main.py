
import os
import time
import uuid
import secrets
import logging
from collections import defaultdict, deque

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException, Depends, Security
from fastapi.security import APIKeyHeader
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, ConfigDict

app = FastAPI(title="API Fraude Securisee", version="1.0.0")


ORIGINES = [
    o.strip()
    for o in os.getenv("ORIGINES_WEB", "").split(",")
    if o.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ORIGINES,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "X-API-Key"],
)

print("Origines CORS autorisees:", ORIGINES)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("fraude")

modele = joblib.load("models/model.pkl")

CLE_API = os.environ["API_KEY"]
LIMITE = int(os.getenv("LIMITE_PAR_MINUTE", "60"))

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)
historique = defaultdict(deque)


class Transaction(BaseModel):
    model_config = ConfigDict(extra="forbid")

    montant: float = Field(gt=0, le=1000000)
    anciennete: int = Field(ge=0, le=600)
    freq_24h: int = Field(ge=0, le=500)
    nuit: int = Field(ge=0, le=1)


class Prediction(BaseModel):
    fraude: bool
    probabilite: float
    version_modele: str
    id_requete: str


def verifier_cle(cle: str = Security(api_key_header)):
    if cle is None or not secrets.compare_digest(cle, CLE_API):
        raise HTTPException(status_code=401, detail="Cle API invalide")

    maintenant = time.monotonic()
    appels = historique[cle]

    while appels and maintenant - appels[0] > 60:
        appels.popleft()

    if len(appels) >= LIMITE:
        raise HTTPException(status_code=429, detail="Trop de requetes")

    appels.append(maintenant)
    return cle


@app.get("/health")
def health():
    return {"statut": "ok", "modele_charge": True}


@app.get("/v1/model-info")
def model_info(cle: str = Depends(verifier_cle)):
    return {
        "version_modele": "1.0.0",
        "variables": ["montant", "anciennete", "freq_24h", "nuit"]
    }


@app.post("/v1/predict", response_model=Prediction)
def predict(transaction: Transaction, cle: str = Depends(verifier_cle)):
    debut = time.perf_counter()

    X = pd.DataFrame([transaction.model_dump()])
    p = float(modele.predict_proba(X)[0, 1])
    identifiant = uuid.uuid4().hex[:8]

    duree = (time.perf_counter() - debut) * 1000

    logger.info(
        "prediction id=%s version=1.0.0 duree_ms=%.1f",
        identifiant, duree
    )

    return Prediction(
        fraude=bool(p >= 0.5),
        probabilite=round(p, 4),
        version_modele="1.0.0",
        id_requete=identifiant
    )

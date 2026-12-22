
import joblib
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)
modele = joblib.load("api/models/model.pkl")

CHAMPS = ["montant", "anciennete", "freq_24h", "nuit"]

BORNES = {
    "montant": (0.01, 1_000_000),
    "anciennete": (0, 600),
    "freq_24h": (0, 500),
    "nuit": (0, 1),
}


@app.route("/", methods=["GET", "POST"])
def verifier():
    resultat = None
    erreur = None

    if request.method == "POST":
        try:
            donnees = {
                champ: float(request.form[champ])
                for champ in CHAMPS
            }
        except (ValueError, KeyError):
            erreur = "Tous les champs doivent etre des nombres."
        else:
            hors_bornes = [
                champ
                for champ, (minimum, maximum) in BORNES.items()
                if not minimum <= donnees[champ] <= maximum
            ]

            champs_entiers = [
                champ
                for champ in ["anciennete", "freq_24h", "nuit"]
                if not donnees[champ].is_integer()
            ]

            if hors_bornes or champs_entiers:
                erreur = "Valeur invalide : " + ", ".join(
                    dict.fromkeys(hors_bornes + champs_entiers)
                )
            else:
                X = pd.DataFrame([donnees])
                p = float(modele.predict_proba(X)[0, 1])

                resultat = {
                    "fraude": p > 0.5,
                    "probabilite": round(p, 4),
                }

    return render_template(
        "verifier.html",
        resultat=resultat,
        erreur=erreur,
        valeurs=request.form,
    )

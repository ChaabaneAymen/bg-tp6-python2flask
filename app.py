# Import des modules (vu dans les slides 46 à 50), ici le module flask installé avec pip (slides 52 à 55 et 87)
# - Flask               : classe permettant d'instancier l'application (slide 98-99)
# - render_template     : retourne un document HTML du dossier "templates" (slides 113 et 115)
# - request             : donne accès aux données envoyées par le formulaire (slides 125 et 132)
# - redirect, url_for   : redirection vers une autre route après un ajout/suppression
#                         (notions complémentaires, non vues dans le cours)
from flask import Flask, render_template, request, redirect, url_for

# Module standard json : transformer une liste de dictionnaires en JSON (slide 33)
import json

# Instanciation de l'application Flask (slide 99)
# Flask cherchera les HTML dans "templates" et le CSS dans "static" (slide 115)
app = Flask(__name__)

# Liste de dictionnaires (slides 31 et 32) : chaque dictionnaire est un ensemble clé:valeur (slide 31)
# Les attributs sont : nom, prenom, points.
# Variable globale (slide 44), modifiable car une liste est modifiable (slide 26)
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15},
]


# Définition d'une fonction (slide 41) qui calcule le résumé du tableau
def calculer_resume():
    # Variable locale à la fonction (slide 44)
    # Nombre de lignes = taille de la liste avec len() (slide 38)
    lignes = len(persons)
    # Total des points : on utilise une liste en compréhension (slide 40) puis sum()
    points = sum([p["points"] for p in persons])
    # On retourne deux valeurs (un tuple, slide 28)
    return lignes, points


# ---------------------------------------------------------------------------
# Route "/" : page d'accueil (index.html)
# @app.route associe une route à une fonction : c'est un décorateur (slides 105 à 108)
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    # Appel d'une fonction (slide 41)
    lignes, points = calculer_resume()
    # render_template retourne index.html (slides 113 et 116) et lui passe des variables
    # qui seront affichées avec les double accolades Jinja (slides 126 et 128)
    return render_template("index.html", persons=persons, lignes=lignes, points=points)


# ---------------------------------------------------------------------------
# Route "/formAdd" : affiche le formulaire d'insertion (formAdd.html)
# ---------------------------------------------------------------------------
@app.route("/formAdd")
def formAdd():
    # Simple page HTML contenant un formulaire (slides 117 et 120)
    return render_template("formAdd.html")


# ---------------------------------------------------------------------------
# Route "/addPerson" : reçoit les données du formulaire (méthode POST, slides 131 et 132)
# En GET (accès direct par l'URL), on affiche simplement le formulaire d'ajout.
# ---------------------------------------------------------------------------
@app.route("/addPerson", methods=["GET", "POST"])
def addPerson():
    # Condition if (slides 35 et 36) : on teste la méthode HTTP utilisée
    if request.method == "POST":
        # request.form contient les champs du formulaire, récupérés par leur "name" (slide 132)
        nom = request.form["nom"]
        prenom = request.form["prenom"]
        points = request.form["points"]

        # Opérateurs logiques et rationnels (slide 34) : on vérifie que les champs sont remplis
        if nom != "" and prenom != "" and points != "":
            # Les données du formulaire sont des chaînes : conversion en entier
            # avec int() (slide 125).
            # try/except évite une erreur si ce n'est pas un nombre (notion complémentaire, non vue dans le cours).
            try:
                points = int(points)
                # Ajout d'un nouveau dictionnaire à la liste (ajout dans une liste, slide 26-27)
                persons.append({"nom": nom, "prenom": prenom, "points": points})
            except ValueError:
                # Points invalides : on ignore l'ajout
                pass
        # Retour à la page d'accueil (la numérotation est recalculée à l'affichage)
        # redirect et url_for (notion complémentaire, non vue dans le cours)
        return redirect(url_for("index"))

    # Cas GET : on affiche le formulaire
    return render_template("formAdd.html")


# ---------------------------------------------------------------------------
# Route "/formDelete" : affiche le formulaire de suppression (formDelete.html)
# ---------------------------------------------------------------------------
@app.route("/formDelete")
def formDelete():
    return render_template("formDelete.html")


# ---------------------------------------------------------------------------
# Route "/deletePerson" : supprime la ligne dont le numéro (id) est envoyé en POST
# ---------------------------------------------------------------------------
@app.route("/deletePerson", methods=["GET", "POST"])
def deletePerson():
    # Condition (slides 35 et 36)
    if request.method == "POST":
        # Récupération du champ name="id" via request.form (slide 132)
        id_saisi = request.form["id"]
        try:
            # Conversion en entier avec int() (slide 125)
            numero = int(id_saisi)
            # Le numéro affiché commence à 1, l'index d'une liste commence à 0 (slide 26)
            if 1 <= numero <= len(persons):
                # Suppression d'un élément de la liste (slide 26-27)
                persons.pop(numero - 1)
        except ValueError:  # try/except (notion complémentaire, non vue dans le cours)
            # Si l'id n'est pas un nombre, on ne supprime rien
            pass
        # redirect et url_for (notion complémentaire, non vue dans le cours)
        return redirect(url_for("index"))

    # Cas GET : on affiche le formulaire de suppression
    return render_template("formDelete.html")


# ---------------------------------------------------------------------------
# Route "/dataJson" : affiche le JSON qui encode persons, lignes et points
# ---------------------------------------------------------------------------
@app.route("/dataJson")
def dataJson():
    lignes, points = calculer_resume()
    # Dictionnaire (slide 31) contenant la liste de dictionnaires persons (slide 32)
    resultat = {"data": persons, "lignes": lignes, "points": points}
    # Transformation en JSON (slide 33)
    donnees_json = json.dumps(resultat, ensure_ascii=False)
    # Affichage du JSON dans la console du serveur avec print() (slide 16)
    print(donnees_json)
    return render_template("dataJson.html", donnees_json=donnees_json)


# Structure d'un programme Python (slide 56) :
# ce bloc lance le serveur de développement Flask sur le port 5000 (slides 90 à 92)
# accessible via 127.0.0.1:5000 ou localhost:5000 (slides 93 à 96)
if __name__ == "__main__":
    app.run(debug=True)
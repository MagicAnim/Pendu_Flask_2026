from flask import Flask, render_template, session, request, redirect
from pendu import Pendu

import os


# On crée l'application
app = Flask("Mon_Pendu")
app.secret_key = os.urandom(32)


# Route de base : Page d'accueil INITIALISE
@app.route("/")
def index():
  # On initialise le jeu du pendu
  session["etat_du_jeu"] = Pendu.initialiser("Magic", 6)
  # On redirige vers notre route jeu
  return redirect("/jeu")

# Route principal du jeu -> On affiche l'état actuel du jeu grâce au cookie "etat_du_jeu" qui contient toutes les données
@app.route("/jeu")
def jeu():
  return render_template('index.html', data = session["etat_du_jeu"])

  
# On lance l'application
app.run("0.0.0.0","3904", debug=True)
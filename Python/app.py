from flask import Flask, render_template, jsonify
from generator import generer_excuse
from config import SUJETS, OBJETS, VERBES

# 1. On crée l'application Flask
app = Flask(__name__)



# 3. La route principale : elle affiche la page HTML
@app.route('/')
def index():
    return render_template('index.html')

# 4. La route "API" : elle renvoie juste une excuse en JSON quand le JS l'appelle
@app.route('/get_excuse')
def get_excuse():
    phrase = generer_excuse()
    return jsonify({"excuse": phrase})

@app.route('/infos')
def infos():
    return jsonify({"sujets": SUJETS, "verbes": VERBES, "objets": OBJETS})


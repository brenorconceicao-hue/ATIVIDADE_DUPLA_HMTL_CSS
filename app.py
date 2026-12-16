from flask import Flask, render_template
from datetime import datetime
app = Flask(__name__)


@app.route("/")
def index():
  return render_template("index.html")


@app.route("/sobre")
def sobre():
  return render_template("sobre.html")


@app.route("/servicos")
def servicos():
  return render_template("servicos.html")

@app.route("/contato")
def contato():
  return render_template("contato.html")

@app.route("/portfolio")
def potfolio():
  return render_template("portfolio.html")

if __name__ == "__main__":
  app.run(debug=True)
  app.run(debug=True)
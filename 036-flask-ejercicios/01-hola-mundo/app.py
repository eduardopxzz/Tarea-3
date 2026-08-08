from flask import Flask

app = Flask(__name__)


@app.route("/")
def inicio():
    return "¡Hola, mundo! Bienvenido a mi primera app en Flask."


if __name__ == "__main__":
    app.run(debug=True)

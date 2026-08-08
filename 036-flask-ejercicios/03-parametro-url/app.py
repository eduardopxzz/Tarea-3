from flask import Flask

app = Flask(__name__)


@app.route("/")
def inicio():
    return "Visita /estudiante/&lt;nombre&gt; para ver un saludo personalizado. Ejemplo: /estudiante/Maria"


@app.route("/estudiante/<nombre>")
def estudiante(nombre):
    return f"Hola, {nombre}. Bienvenido(a) al curso de Desarrollo Web."


if __name__ == "__main__":
    app.run(debug=True)

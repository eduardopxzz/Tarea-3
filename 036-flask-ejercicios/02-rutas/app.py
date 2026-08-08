from flask import Flask

app = Flask(__name__)


@app.route("/")
def inicio():
    return "Página de inicio: bienvenido al curso de Desarrollo Web."


@app.route("/contacto")
def contacto():
    return "Página de contacto: escríbenos a contacto@umg.edu.gt"


@app.route("/cursos")
def cursos():
    return "Página de cursos: Desarrollo Web, Bases de Datos, Programación Orientada a Objetos."


if __name__ == "__main__":
    app.run(debug=True)

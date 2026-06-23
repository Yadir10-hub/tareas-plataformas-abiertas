from flask import Flask, jsonify, request

app = Flask(__name__)


# Ruta principal: indica que la API está funcionando y lista los endpoints
@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensaje": "La API de estudiantes está funcionando correctamente",
        "endpoints": [
            "/estudiantes/api/v1/hola",
            "/estudiantes/api/v1/saludo?nombre=Yadir",
            "/estudiantes/api/v1/saludo",
            "/estudiantes/api/v1/info"
        ]
    })


# Endpoint 1: mensaje genérico de bienvenida
@app.route("/estudiantes/api/v1/hola", methods=["GET"])
def hola():
    return jsonify({
        "mensaje": "Bienvenido a la API de estudiantes"
    })


# Endpoint 2: saludo personalizado (?nombre=Yadir)
@app.route("/estudiantes/api/v1/saludo", methods=["GET"])
def saludo():
    nombre = request.args.get("nombre")

    if not nombre:
        return jsonify({
            "mensaje": "Debe de ingresar el nombre del estudiante"
        })

    return jsonify({
        "saludo": f"Hola {nombre}"
    })


# Endpoint 3: información básica de la API
@app.route("/estudiantes/api/v1/info", methods=["GET"])
def info():
    return jsonify({
        "api": "estudiantes",
        "version": "1.0",
        "estado": "activa"
    })


if __name__ == "__main__":
    app.run(debug=True)

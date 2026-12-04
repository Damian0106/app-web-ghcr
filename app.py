from flask import Flask, jsonify


def sumar(a, b):
    return a + b


def create_app():
    app = Flask(__name__)

    @app.get("/")
    def inicio():
        return jsonify(mensaje="Aplicación web de ejemplo", rutas=["/health", "/sumar/<a>/<b>"])

    @app.get("/health")
    def health():
        return jsonify(estado="ok")

    @app.get("/sumar/<int:a>/<int:b>")
    def ruta_sumar(a, b):
        return jsonify(a=a, b=b, resultado=sumar(a, b))

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

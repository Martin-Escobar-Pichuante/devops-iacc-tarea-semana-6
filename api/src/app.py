import os
from flask import Flask, jsonify

app = Flask(__name__)

# Catálogo simulado de documentos para la unidad administrativa
DOCUMENTOS = [
    {"id": 1, "titulo": "Manual de Procedimientos Administrativos", "categoria": "Normativa", "version": "v2.1"},
    {"id": 2, "titulo": "Instructivo de Gestión Documental", "categoria": "Operaciones", "version": "v1.4"},
    {"id": 3, "titulo": "Política de Seguridad de la Información", "categoria": "Seguridad", "version": "v3.0"}
]

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "entorno": os.getenv("APP_ENV", "local")}), 200

@app.route("/api/documentos", methods=["GET"])
def get_documentos():
    return jsonify({"total": len(DOCUMENTOS), "documentos": DOCUMENTOS}), 200

if __name__ == "__main__":
    port = int(os.getenv("API_PORT", 5000))
    app.run(host="0.0.0.0", port=port)
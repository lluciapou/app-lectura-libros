from datetime import datetime
from flask import Flask, jsonify, render_template
import json

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/libros')
def obtener_libros():
    with open('libros.json', encoding='utf-8') as f:
        data = json.load(f)
    return jsonify(data)

@app.route('/comprar/<int:indice>', methods=['POST'])
def comprar_libro(indice):
    with open('libros.json', encoding='utf-8') as f:
        data = json.load(f)
    if 0 <= indice < len(data):
        libro = data[indice]
        compra = {
            "titulo": libro["titulo"],
            "autor": libro["autor"],
            "precio": libro["precio"],
            "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        # Guardar en compras.json
        try:
            with open('compras.json', encoding='utf-8') as f:
                compras = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            compras = []

        compras.append(compra)

        with open('compras.json', 'w', encoding='utf-8') as f:
            json.dump(compras, f, ensure_ascii=False, indent=2)

        return jsonify({'mensaje': f"Has comprado la lectura de '{libro['titulo']}' por €{libro['precio']}"})
    else:
        return jsonify({'error': 'Libro no encontrado'}), 404


@app.route('/detalle/<int:indice>')
def detalle_libro(indice):
    with open('libros.json', encoding='utf-8') as f:
        data = json.load(f)
    if 0 <= indice < len(data):
        libro = data[indice]
        return render_template('detalle.html', libro=libro)
    else:
        return "Libro no encontrado", 404
@app.route('/leer/<int:indice>')
def leer_libro(indice):
    with open('libros.json', encoding='utf-8') as f:
        data = json.load(f)
    if 0 <= indice < len(data):
        libro = data[indice]
        return render_template('lectura.html', libro=libro)
    else:
        return "Lectura no disponible", 404


if __name__ == '__main__':
    app.run(debug=True)

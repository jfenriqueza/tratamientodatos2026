from flask import Flask, jsonify, request

app = Flask(__name__)  # inicializa una app tipo flask

@app.route('/')
def home():  # ruta principal
    return jsonify({"mensaje": "bienvenidos a mi microservicio"})

@app.route('/api/restar', methods=['POST'])
def restar():
    # CORRECCIÓN: request.json es propiedad, no método
    data = request.get_json()  
    a = data.get('a')
    b = data.get('b')

    if a is None or b is None:
        return jsonify({'error': 'parámetros requeridos'}), 400  # es más apropiado que 500
    
    # CORRECCIÓN: asegurar que sean números
    try:
        resultado = float(a) - float(b)
        return jsonify({'resultado': resultado})
    except (ValueError, TypeError):
        return jsonify({'error': 'los parámetros deben ser números'}), 400

@app.route('/api/info', methods=['GET'])
def info():
    return jsonify({
        'nombre': 'microservicio clase 1',
        'version': '1.0.0'
    })

if __name__ == '__main__':  # ✅ CORREGIDO: doble underscore
    app.run(debug=True, host='0.0.0.0', port=8080)
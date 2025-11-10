from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'ok',
        'message': 'Backend conectado correctamente!',
        'service': 'Python Flask Backend'
    }), 200

@app.route('/api/message', methods=['GET'])
def get_message():
    return jsonify({
        'message': 'Hola desde el backend Python Flask en Docker! editado nuevamente',
        'status': 'success'
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

from flask import Flask, jsonify, request, session
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///experiencias.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

CORS(app, supports_credentials=True)
db = SQLAlchemy(app)

# Modelo de Experiencia Laboral
class Experiencia(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    empresa = db.Column(db.String(200), nullable=False)
    cargo = db.Column(db.String(200), nullable=False)
    fecha_inicio = db.Column(db.String(50), nullable=False)
    fecha_fin = db.Column(db.String(50), nullable=True)
    descripcion = db.Column(db.Text, nullable=False)
    tecnologias = db.Column(db.String(500), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'empresa': self.empresa,
            'cargo': self.cargo,
            'fecha_inicio': self.fecha_inicio,
            'fecha_fin': self.fecha_fin if self.fecha_fin else 'Actualidad',
            'descripcion': self.descripcion,
            'tecnologias': self.tecnologias.split(',') if self.tecnologias else [],
            'created_at': self.created_at.isoformat()
        }

# Credenciales hardcodeadas
ADMIN_USER = 'admin'
ADMIN_PASS = 'admin'

# Crear tablas y datos de prueba
with app.app_context():
    db.create_all()

    # Agregar experiencias de ejemplo si no existen
    if Experiencia.query.count() == 0:
        experiencias_ejemplo = [
            Experiencia(
                empresa="Tech Corp",
                cargo="Desarrollador Full Stack",
                fecha_inicio="2022-01",
                fecha_fin="2024-03",
                descripcion="Desarrollo de aplicaciones web usando Python, Flask, React y Docker. Implementación de microservicios y APIs REST.",
                tecnologias="Python,Flask,React,Docker,PostgreSQL"
            ),
            Experiencia(
                empresa="StartUp Innovadora",
                cargo="Desarrollador Backend",
                fecha_inicio="2020-06",
                fecha_fin="2021-12",
                descripcion="Diseño e implementación de servicios backend escalables. Optimización de bases de datos y mejora de rendimiento.",
                tecnologias="Python,Django,Redis,MySQL,AWS"
            ),
            Experiencia(
                empresa="Consultora Digital",
                cargo="Desarrollador Junior",
                fecha_inicio="2019-03",
                fecha_fin="2020-05",
                descripcion="Desarrollo de sitios web corporativos y sistemas internos. Mantenimiento de código legacy y migración a nuevas tecnologías.",
                tecnologias="JavaScript,Node.js,Express,MongoDB"
            )
        ]
        for exp in experiencias_ejemplo:
            db.session.add(exp)
        db.session.commit()
        print("✓ Datos de ejemplo creados")

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'ok',
        'message': 'Backend conectado correctamente!',
        'service': 'Portfolio Backend'
    }), 200

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if username == ADMIN_USER and password == ADMIN_PASS:
        session['logged_in'] = True
        session['username'] = username
        return jsonify({
            'success': True,
            'message': 'Login exitoso',
            'user': username
        }), 200
    else:
        return jsonify({
            'success': False,
            'message': 'Credenciales incorrectas'
        }), 401

@app.route('/api/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({
        'success': True,
        'message': 'Logout exitoso'
    }), 200

@app.route('/api/check-auth', methods=['GET'])
def check_auth():
    is_logged_in = session.get('logged_in', False)
    return jsonify({
        'authenticated': is_logged_in,
        'user': session.get('username') if is_logged_in else None
    }), 200

@app.route('/api/experiencias', methods=['GET'])
def get_experiencias():
    experiencias = Experiencia.query.order_by(Experiencia.created_at.desc()).all()
    return jsonify({
        'success': True,
        'experiencias': [exp.to_dict() for exp in experiencias]
    }), 200

@app.route('/api/experiencias', methods=['POST'])
def create_experiencia():
    # Verificar autenticación
    if not session.get('logged_in'):
        return jsonify({
            'success': False,
            'message': 'No autorizado. Debe iniciar sesión.'
        }), 401

    data = request.get_json()

    # Validar datos requeridos
    required_fields = ['empresa', 'cargo', 'fecha_inicio', 'descripcion']
    for field in required_fields:
        if not data.get(field):
            return jsonify({
                'success': False,
                'message': f'El campo {field} es requerido'
            }), 400

    try:
        nueva_experiencia = Experiencia(
            empresa=data['empresa'],
            cargo=data['cargo'],
            fecha_inicio=data['fecha_inicio'],
            fecha_fin=data.get('fecha_fin'),
            descripcion=data['descripcion'],
            tecnologias=','.join(data.get('tecnologias', [])) if isinstance(data.get('tecnologias'), list) else data.get('tecnologias', '')
        )

        db.session.add(nueva_experiencia)
        db.session.commit()

        return jsonify({
            'success': True,
            'message': 'Experiencia agregada exitosamente',
            'experiencia': nueva_experiencia.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'Error al crear experiencia: {str(e)}'
        }), 500

@app.route('/api/experiencias/<int:id>', methods=['DELETE'])
def delete_experiencia(id):
    # Verificar autenticación
    if not session.get('logged_in'):
        return jsonify({
            'success': False,
            'message': 'No autorizado. Debe iniciar sesión.'
        }), 401

    experiencia = Experiencia.query.get(id)
    if not experiencia:
        return jsonify({
            'success': False,
            'message': 'Experiencia no encontrada'
        }), 404

    try:
        db.session.delete(experiencia)
        db.session.commit()

        return jsonify({
            'success': True,
            'message': 'Experiencia eliminada exitosamente'
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'Error al eliminar experiencia: {str(e)}'
        }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

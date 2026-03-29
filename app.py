from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_restx import Api

db = SQLAlchemy()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///logistica.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JWT_SECRET_KEY'] = ''  

    db.init_app(app)
    jwt.init_app(app)

    # Configurar Flask-Restx para documentación
    api = Api(app, version='1.0', title='API de Monitoreo de Envíos',
              description='Documentación de la API para el monitoreo de envíos')

    # Asegurar que los namespaces se importen correctamente
    from internal_api import internal_bp as internal_ns
    from public_api import public_bp as public_ns
    from sync_api import sync_bp as sync_ns

    # Registrar namespaces con nombres claros
    api.add_namespace(internal_ns, path='/api')
    api.add_namespace(public_ns, path='/api/public')
    api.add_namespace(sync_ns, path='/api/sync')

    # Crear tablas
    with app.app_context():
        db.create_all()

    # Ruta de autenticación
    from auth import authenticate
    @app.route('/auth/login', methods=['POST'])
    def login():
        return jsonify({'message': 'Login endpoint'})

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
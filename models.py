from app import db
from datetime import datetime

class Cliente(db.Model):
    __tablename__ = 'clientes'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    correo = db.Column(db.String(100), unique=True, nullable=False)
    telefono = db.Column(db.String(20))
    empresa = db.Column(db.String(100))
    fecha_registro = db.Column(db.DateTime, default=datetime.utcnow)

    envios = db.relationship('Envio', backref='cliente', lazy=True)

class Transportista(db.Model):
    __tablename__ = 'transportistas'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    tipo_servicio = db.Column(db.String(50))
    pais = db.Column(db.String(50))
    endpoint_api = db.Column(db.String(200))

    envios = db.relationship('Envio', backref='transportista', lazy=True)

class Envio(db.Model):
    __tablename__ = 'envios'
    id = db.Column(db.Integer, primary_key=True)
    tracking_number = db.Column(db.String(50), unique=True, nullable=False)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)
    transportista_id = db.Column(db.Integer, db.ForeignKey('transportistas.id'), nullable=False)
    origen = db.Column(db.String(200))
    destino = db.Column(db.String(200))
    fecha_envio = db.Column(db.DateTime, default=datetime.utcnow)
    estado_actual = db.Column(db.String(50), default='registrado')

    eventos = db.relationship('Evento', backref='envio', lazy=True, cascade='all, delete-orphan')

class Evento(db.Model):
    __tablename__ = 'eventos'
    id = db.Column(db.Integer, primary_key=True)
    tracking_number = db.Column(db.String(50), db.ForeignKey('envios.tracking_number'), nullable=False)
    estado = db.Column(db.String(50), nullable=False)
    ubicacion = db.Column(db.String(200))
    fecha_evento = db.Column(db.DateTime, default=datetime.utcnow)
    descripcion = db.Column(db.String(500))
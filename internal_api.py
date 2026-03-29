from flask_restx import Namespace, Resource
from flask import request, jsonify
from flask_jwt_extended import jwt_required
from models import db, Cliente, Transportista, Envio, Evento
from auth import admin_required
from datetime import datetime

internal_bp = Namespace('internal', description='Operaciones internas')

# ------------------- Clientes -------------------
@internal_bp.route('/clientes')
class ClientesResource(Resource):
    @jwt_required()
    @admin_required
    def post(self):
        data = request.get_json()
        required = ['nombre', 'correo']
        if not all(k in data for k in required):
            return jsonify({'error': 'Faltan campos requeridos'}), 400

        if Cliente.query.filter_by(correo=data['correo']).first():
            return jsonify({'error': 'El correo ya existe'}), 400

        cliente = Cliente(
            nombre=data['nombre'],
            correo=data['correo'],
            telefono=data.get('telefono'),
            empresa=data.get('empresa')
        )
        db.session.add(cliente)
        db.session.commit()
        return jsonify({'id': cliente.id, 'message': 'Cliente creado'}), 201

    @jwt_required()
    def get(self):
        clientes = Cliente.query.all()
        return jsonify([{
            'id': c.id,
            'nombre': c.nombre,
            'correo': c.correo,
            'telefono': c.telefono,
            'empresa': c.empresa
        } for c in clientes])

@internal_bp.route('/clientes/<int:id>')
class ClienteResource(Resource):
    @jwt_required()
    def get(self, id):
        cliente = Cliente.query.get_or_404(id)
        return jsonify({
            'id': cliente.id,
            'nombre': cliente.nombre,
            'correo': cliente.correo,
            'telefono': cliente.telefono,
            'empresa': cliente.empresa,
            'fecha_registro': cliente.fecha_registro.isoformat()
        })

    @jwt_required()
    @admin_required
    def put(self, id):
        cliente = Cliente.query.get_or_404(id)
        data = request.get_json()
        cliente.nombre = data.get('nombre', cliente.nombre)
        cliente.correo = data.get('correo', cliente.correo)
        cliente.telefono = data.get('telefono', cliente.telefono)
        cliente.empresa = data.get('empresa', cliente.empresa)
        db.session.commit()
        return jsonify({'message': 'Cliente actualizado'})

# ------------------- Transportistas -------------------
@internal_bp.route('/proveedores')
class TransportistasResource(Resource):
    @jwt_required()
    @admin_required
    def post(self):
        data = request.get_json()
        required = ['nombre', 'pais']
        if not all(k in data for k in required):
            return jsonify({'error': 'Faltan campos requeridos'}), 400

        transportista = Transportista(
            nombre=data['nombre'],
            tipo_servicio=data.get('tipo_servicio'),
            pais=data['pais'],
            endpoint_api=data.get('endpoint_api')
        )
        db.session.add(transportista)
        db.session.commit()
        return jsonify({'id': transportista.id, 'message': 'Transportista registrado'}), 201

    @jwt_required()
    def get(self):
        transportistas = Transportista.query.all()
        return jsonify([{
            'id': t.id,
            'nombre': t.nombre,
            'tipo_servicio': t.tipo_servicio,
            'pais': t.pais,
            'endpoint_api': t.endpoint_api
        } for t in transportistas])

# ------------------- Envíos -------------------
@internal_bp.route('/envios')
class EnviosResource(Resource):
    @jwt_required()
    @admin_required
    def post(self):
        data = request.get_json()
        required = ['tracking_number', 'cliente_id', 'transportista_id', 'origen', 'destino']
        if not all(k in data for k in required):
            return jsonify({'error': 'Faltan campos requeridos'}), 400

        # Verificar que cliente y transportista existan
        cliente = Cliente.query.get(data['cliente_id'])
        transportista = Transportista.query.get(data['transportista_id'])
        if not cliente or not transportista:
            return jsonify({'error': 'Cliente o transportista no existe'}), 400

        if Envio.query.filter_by(tracking_number=data['tracking_number']).first():
            return jsonify({'error': 'El tracking number ya existe'}), 400

        envio = Envio(
            tracking_number=data['tracking_number'],
            cliente_id=data['cliente_id'],
            transportista_id=data['transportista_id'],
            origen=data['origen'],
            destino=data['destino'],
            estado_actual='registrado'
        )
        db.session.add(envio)
        # Crear evento inicial
        evento = Evento(
            tracking_number=data['tracking_number'],
            estado='registrado',
            ubicacion=data['origen'],
            descripcion='Envío registrado en el sistema'
        )
        db.session.add(evento)
        db.session.commit()
        return jsonify({'tracking_number': envio.tracking_number, 'message': 'Envío registrado'}), 201

    @jwt_required()
    def get(self):
        envios = Envio.query.all()
        return jsonify([{
            'tracking_number': e.tracking_number,
            'cliente_id': e.cliente_id,
            'transportista_id': e.transportista_id,
            'origen': e.origen,
            'destino': e.destino,
            'fecha_envio': e.fecha_envio.isoformat(),
            'estado_actual': e.estado_actual
        } for e in envios])

@internal_bp.route('/envios/<string:tracking>')
class EnvioResource(Resource):
    @jwt_required()
    def get(self, tracking):
        envio = Envio.query.filter_by(tracking_number=tracking).first_or_404()
        return jsonify({
            'tracking_number': envio.tracking_number,
            'cliente_id': envio.cliente_id,
            'transportista_id': envio.transportista_id,
            'origen': envio.origen,
            'destino': envio.destino,
            'fecha_envio': envio.fecha_envio.isoformat(),
            'estado_actual': envio.estado_actual
        })

@internal_bp.route('/envios/eventos', methods=['POST'])
@jwt_required()
@admin_required
def registrar_evento_manual():
    data = request.get_json()
    required = ['tracking_number', 'estado', 'ubicacion']
    if not all(k in data for k in required):
        return jsonify({'error': 'Faltan campos requeridos'}), 400

    envio = Envio.query.filter_by(tracking_number=data['tracking_number']).first()
    if not envio:
        return jsonify({'error': 'Envío no encontrado'}), 404

    evento = Evento(
        tracking_number=data['tracking_number'],
        estado=data['estado'],
        ubicacion=data['ubicacion'],
        descripcion=data.get('descripcion', '')
    )
    # Actualizar estado actual del envío
    envio.estado_actual = data['estado']
    db.session.add(evento)
    db.session.commit()
    return jsonify({'message': 'Evento registrado'}), 201
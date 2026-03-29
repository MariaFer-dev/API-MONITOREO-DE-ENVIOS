from flask_restx import Namespace, Resource
from flask import jsonify, request
from models import db, Envio, Evento
from external_mock import obtener_estado_externo

sync_bp = Namespace('sync', description='Sincronización de datos externos')

@sync_bp.route('/<string:tracking>')
class SyncResource(Resource):
    def post(self, tracking):
        # 1. Consumir API externa simulada
        data_externa = obtener_estado_externo(tracking)
        if not data_externa:
            return jsonify({'error': 'No se encontró información externa para este tracking'}), 404

        # 2. Buscar el envío en nuestra base de datos
        envio = Envio.query.filter_by(tracking_number=tracking).first()
        if not envio:
            return jsonify({'error': 'Envío no registrado internamente'}), 404

        # 3. Mapear estado externo a interno
        estado_map = {
            'in_transit': 'en tránsito',
            'delivered': 'entregado',
            'in_distribution': 'en centro de distribución',
            'out_for_delivery': 'en reparto',
            'incident': 'incidente'
        }
        estado_interno = estado_map.get(data_externa['status'], data_externa['status'])

        # 4. Crear evento y actualizar estado del envío
        evento = Evento(
            tracking_number=tracking,
            estado=estado_interno,
            ubicacion=data_externa['location'],
            descripcion=f"Actualizado desde proveedor externo: {data_externa.get('status', '')}"
        )
        envio.estado_actual = estado_interno
        db.session.add(evento)
        db.session.commit()

        return jsonify({
            'message': 'Estado sincronizado',
            'estado': estado_interno
        }), 200
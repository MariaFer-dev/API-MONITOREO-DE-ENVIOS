from flask import jsonify
from flask_restx import Namespace, Resource
from models import db, Envio, Evento

public_bp = Namespace('public', description='Operaciones públicas')

@public_bp.route('/tracking/<string:tracking>')
class TrackingResource(Resource):
    def get(self, tracking):
        envio = Envio.query.filter_by(tracking_number=tracking).first_or_404()
        ultimo_evento = Evento.query.filter_by(tracking_number=tracking).order_by(Evento.fecha_evento.desc()).first()
        return jsonify({
            'tracking_number': envio.tracking_number,
            'status': envio.estado_actual,
            'last_location': ultimo_evento.ubicacion if ultimo_evento else None,
            'estimated_delivery': '2026-03-18' 
        })

@public_bp.route('/tracking/<string:tracking>/history')
class TrackingHistoryResource(Resource):
    def get(self, tracking):
        envio = Envio.query.filter_by(tracking_number=tracking).first_or_404()
        eventos = Evento.query.filter_by(tracking_number=tracking).order_by(Evento.fecha_evento).all()
        return jsonify([{
            'estado': e.estado,
            'ubicacion': e.ubicacion,
            'fecha_evento': e.fecha_evento.isoformat(),
            'descripcion': e.descripcion
        } for e in eventos])
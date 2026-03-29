# Simulación de API externa de tracking
MOCK_TRACKING = {
    "TRK123456": {
        "tracking_number": "TRK123456",
        "status": "in_transit",
        "location": "Bogotá - Centro Logístico",
        "timestamp": "2026-03-14T10:00:00"
    },
    "TRK789012": {
        "tracking_number": "TRK789012",
        "status": "delivered",
        "location": "Medellín - Destino",
        "timestamp": "2026-03-15T14:30:00"
    }
}

def obtener_estado_externo(tracking_number):
    """Simula llamada a API externa"""
    return MOCK_TRACKING.get(tracking_number)
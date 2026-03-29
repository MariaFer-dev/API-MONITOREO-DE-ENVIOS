# Monitoreo de Envíos API

API REST construida con Flask para gestionar y consultar envíos, incluyendo:

- Operaciones internas (clientes, transportistas, envíos y eventos).
- Operaciones públicas de tracking.
- Sincronización de estados desde un proveedor externo simulado.

## Tecnologías

- Python
- Flask
- Flask-RESTX (documentación Swagger)
- Flask-SQLAlchemy
- Flask-JWT-Extended
- SQLite

## Estructura del proyecto

```text
.
├── app.py
├── auth.py
├── internal_api.py
├── public_api.py
├── sync_api.py
├── external_mock.py
├── models.py
├── postman_collection.json
└── requirements.txt
```

## Requisitos

- Python 3.12.13 recomendado
- Entorno virtual (recomendado)

## Instalación

1. Crear y activar entorno virtual:

```powershell
python -m venv venv
venv\Scripts\Activate
```

2. Instalar dependencias:

```powershell
pip install -r requirements.txt
```

3. Ejecutar la aplicación:

```powershell
python app.py
```

La API inicia por defecto en:

- http://localhost:5000

## Base de datos

- Se usa SQLite con la URI: `sqlite:///logistica.db`.
- Las tablas se crean automáticamente al iniciar la app (`db.create_all()`).

## Documentación Swagger

Flask-RESTX expone la documentación interactiva en la raíz:

- http://localhost:5000/

## Endpoints principales

### Autenticación

- `POST /auth/login`

### API interna (protegida con JWT)

- `POST /api/clientes` (admin)
- `GET /api/clientes`
- `GET /api/clientes/<id>`
- `PUT /api/clientes/<id>` (admin)
- `POST /api/proveedores` (admin)
- `GET /api/proveedores`
- `POST /api/envios` (admin)
- `GET /api/envios`
- `GET /api/envios/<tracking>`
- `POST /api/envios/eventos` (admin)

### API pública

- `GET /api/public/tracking/<tracking>`
- `GET /api/public/tracking/<tracking>/history`

### Sincronización externa

- `POST /api/sync/<tracking>`

## Colección Postman

Incluye ejemplos de requests en:

- `postman_collection.json`

Flujo sugerido para pruebas:

1. Login y guardar token JWT.
2. Crear cliente.
3. Crear transportista.
4. Registrar envío.
5. Consultar tracking público.
6. Ejecutar sincronización externa.

## Datos de prueba del mock externo

El mock externo define tracking de ejemplo en `external_mock.py`:

- TRK123456
- TRK789012

## Notas importantes del estado actual

- `JWT_SECRET_KEY` está vacío en `app.py`. Debe configurarse para emitir/validar tokens correctamente.
- El endpoint `POST /auth/login` actualmente responde un mensaje de placeholder y no devuelve token.
- En `public_api.py` se usa `jsonify` sin import explícito, lo que puede causar error al invocar endpoints públicos.

## Mejoras recomendadas

- Configurar variables de entorno para secretos y parámetros.
- Completar el flujo real de autenticación retornando JWT en login.
- Agregar validaciones de esquema (por ejemplo, con Marshmallow o Pydantic).
- Incorporar pruebas automatizadas.
- Versionar base de datos con migraciones (Flask-Migrate).

## Licencia

Definir licencia del proyecto (por ejemplo, MIT) según tus necesidades.


- `Maria Fernanda`
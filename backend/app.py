import os
from flask import Flask, send_from_directory
from flask_cors import CORS
from flask_bcrypt import Bcrypt
from scheduler import iniciar_cron


# --- 1. Creación e Inicialización ---
app = Flask(__name__)
bcrypt = Bcrypt(app)

# --- 2. Configuración ---
app.config['SECRET_KEY'] = os.environ['SECRET_KEY']  # definir en el archivo .env o en el servidor

# --- 3. Inicializar extensiones ---
CORS(app)

iniciar_cron()

# --- 2. Configurar carpeta de subida ---
UPLOAD_FOLDER = os.path.join(os.getcwd(), "upload")
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# --- 3. Ruta pública para servir imágenes ---
@app.route("/upload/<filename>")
def uploaded_file(filename):
    return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

# --- 4. Registro de Blueprints ---
from auth import auth_bp
from usuarios import usuarios_bp
from jornadas import jornadas_bp
from catalogo_jornadas import catalogo_bp
from noticias_routes import noticias_bp
from participaciones import participaciones_bp
from solicitudes import solicitudes_bp
from contacto_routes import contacto_bp


app.register_blueprint(contacto_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(usuarios_bp)
app.register_blueprint(jornadas_bp)
app.register_blueprint(noticias_bp)
app.register_blueprint(catalogo_bp)
app.register_blueprint(participaciones_bp)
app.register_blueprint(solicitudes_bp)



@app.route('/uploads/<path:filename>')
def serve_uploaded_file(filename):
    upload_path = os.path.join(app.root_path, 'static', 'uploads', 'solicitudes')
    return send_from_directory(upload_path, filename)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=os.environ.get('FLASK_DEBUG') == '1')



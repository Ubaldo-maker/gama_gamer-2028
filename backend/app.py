from flask import Flask
from src.config.settings import Config
from src.routes.health_routes import health_bp
from src.routes.equipo_routes import equipo_bp
from src.routes.usuario_routes import usuario_bp
from src.routes.auth_routes import auth_bp
from src.routes.reserva_routes import reserva_bp
from src.routes.torneo_routes import torneo_bp
from src.routes.preinscripcion_routes import preinscripcion_bp



# Crear la aplicación Flask
app = Flask(__name__)

# Cargar la configuración
app.config.from_object(Config)
app.config["SESSION_COOKIE_SECURE"] = False

# Registrar las rutas
app.register_blueprint(health_bp)
app.register_blueprint(equipo_bp)
app.register_blueprint(usuario_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(reserva_bp)
app.register_blueprint(torneo_bp)
app.register_blueprint(preinscripcion_bp)



@app.route("/")
def inicio():
    return "¡Bienvenido a Gama Gamer!"


if __name__ == "__main__":
    app.run(debug=True)
from .inicio_routes import inicio_bp
from .cuenta_routes import cuenta_bp
from .operacion_routes import operacion_bp

def registrar_blueprints(app):

    app.register_blueprint(inicio_bp)
    app.register_blueprint(cuenta_bp)
    app.register_blueprint(operacion_bp)
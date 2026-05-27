from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()


def create_app():
    app = Flask(__name__)

    # ── Configuración ──────────────────────────────────────────────────────────
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///medicontrol.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = "medicontrol-secret-2026"

    # ── Inicializar extensiones ────────────────────────────────────────────────
    db.init_app(app)
    migrate.init_app(app, db)

    # ── Importar modelos (necesario para que Migrate los detecte) ──────────────
    from app.bp_medicos.models import Medico       # noqa: F401
    from app.bp_pacientes.models import Paciente   # noqa: F401
    from app.bp_citas.models import Cita           # noqa: F401

    # ── Registrar Blueprints con prefijos ──────────────────────────────────────
    from app.bp_medicos.routes import bp_medicos
    from app.bp_pacientes.routes import bp_pacientes
    from app.bp_citas.routes import bp_citas

    app.register_blueprint(bp_medicos,   url_prefix="/medicos")
    app.register_blueprint(bp_pacientes, url_prefix="/pacientes")
    app.register_blueprint(bp_citas,     url_prefix="/citas")

    # ── Ruta raíz ─────────────────────────────────────────────────────────────
    from flask import redirect, url_for

    @app.route("/")
    def index():
        return redirect(url_for("medicos.listar"))

    return app

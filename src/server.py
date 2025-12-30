from flask import Blueprint, Flask
from controllers.health_controller import health_bp

app = Flask(__name__)
app.register_blueprint(health_bp)

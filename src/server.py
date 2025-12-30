from flask import Flask
from controllers.health_controller import health_bp
from controllers.message_controller import message_bp


app = Flask(__name__)
app.register_blueprint(health_bp)
app.register_blueprint(message_bp)

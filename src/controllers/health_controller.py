import datetime
from flask import Blueprint, jsonify

health_bp = Blueprint('health', __name__)


@health_bp.route('/health', methods=['GET'])
def health():
    return jsonify({
      "status": "OK",
      "timestamp": datetime.datetime.now().isoformat()
    }), 200

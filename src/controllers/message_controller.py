from flask import Blueprint, jsonify, request
from services.message_service import message_service as service

message_bp = Blueprint('message', __name__)


@message_bp.route('/message', methods=['GET'])
def get_random_message():
    msg = service.get_random_message()
    if not msg:
        return jsonify({"error": "No message found"}), 404
    return jsonify({
      "id": msg.id,
      "text": msg.text,
      "enabled": msg.enabled,
      "updated_at": msg.updated_at.isoformat(),
      "created_at": msg.created_at.isoformat()
    }), 200


@message_bp.route("/message", methods=["POST"])
def create_message():
  data = request.get_json()
  if not data or "text" not in data:
    return jsonify({"error": "Missing 'text'"}), 400
  msg = service.create_message(data)
  return jsonify({
    "id": msg.id,
    "text": msg.text,
    "enabled": msg.enabled,
    "created_at": msg.created_at.isoformat(),
    "updated_at": msg.updated_at.isoformat(),
  }), 201


@message_bp.route("/message/<string:id>", methods=["PUT"])
def update_message(id):
  data = request.get_json()
  data["id"] = id
  msg = service.update_message(data)
  if not msg:
    return jsonify({"error": "Message not found"}), 404
  return jsonify({
    "id": msg.id,
    "text": msg.text,
    "enabled": msg.enabled,
    "created_at": msg.created_at.isoformat(),
    "updated_at": msg.updated_at.isoformat(),
  }), 200


@message_bp.route("/message/<string:id>", methods=["DELETE"])
def delete_message(id):
  deleted = service.delete_message(id)

  if not deleted:
    return jsonify({"error": "Message not found"}), 404

  return "", 204

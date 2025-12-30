import datetime
from flask import Blueprint, jsonify, request
from services.message_service import message_service as service

message_bp = Blueprint('message', __name__)

@message_bp.route('/message', methods=['GET'])
def get_random_message():
  return service.get_random_message()

@message_bp.route('/message', methods=['POST'])
def create_message():
  data = request.get_json()
  return service.create_message(data)

@message_bp.route('/message/<string:id>', methods=['PUT'])
def update_message():
  data = request.get_json()
  return service.update_message(data)

@message_bp.route('/message/<string:id>', methods=['DELETE'])
def delete_message():
  return service.delete_message(data)

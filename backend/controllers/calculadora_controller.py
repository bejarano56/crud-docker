from flask import Blueprint, request, jsonify
from models.calculadora import CalculadoraService

bp = Blueprint('calculadora', __name__, url_prefix='/api/operaciones')
service = CalculadoraService()

@bp.route('/', methods=['GET'])
def list_operaciones():
    result = service.obtener_todas()
    return jsonify(result), 200

@bp.route('/<int:id>', methods=['GET'])
def get_operacion(id):
    result = service.obtener_por_id(id)
    if result:
        return jsonify(result), 200
    return jsonify({"message": "Operación no encontrada"}), 404

@bp.route('/', methods=['POST'])
def create_operacion():
    data = request.get_json()
    descripcion = data.get('descripcion')
    valor = data.get('valor')
    if descripcion is None or valor is None:
        return jsonify({"message": "Datos incompletos"}), 400
    new_id = service.crear(descripcion, valor)
    return jsonify({"id": new_id, "message": "Operación creada"}), 201

@bp.route('/<int:id>', methods=['PUT'])
def update_operacion(id):
    data = request.get_json()
    descripcion = data.get('descripcion')
    valor = data.get('valor')
    if descripcion is None or valor is None:
        return jsonify({"message": "Datos incompletos"}), 400
    affected = service.actualizar(id, descripcion, valor)
    if affected:
        return jsonify({"message": "Operación actualizada"}), 200
    return jsonify({"message": "Operación no encontrada"}), 404

@bp.route('/<int:id>', methods=['DELETE'])
def delete_operacion(id):
    affected = service.eliminar(id)
    if affected:
        return jsonify({"message": "Operación eliminada"}), 200
    return jsonify({"message": "Operación no encontrada"}), 404

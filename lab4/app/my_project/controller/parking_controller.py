# lab4/app/my_project/controller/parking_controller.py
from flask import Blueprint, request, jsonify
# ВИПРАВЛЕНО: Відносний імпорт до sibling-папки service
from ..service.parking_service import ParkingService

# ... (решта коду залишається без змін)
# Створення Blueprint для контролера
parking_bp = Blueprint('parking', __name__, url_prefix='/api/lots')
parking_service = ParkingService()

# 1. Вивід даних з таблиці (GET)
@parking_bp.route('/', methods=['GET'])
def get_all_lots():
    lots = parking_service.get_all_lots()
    return jsonify(lots), 200

# 2. Вставка даних у таблицю (POST)
@parking_bp.route('/', methods=['POST'])
def create_lot():
    data = request.get_json()
    new_id = parking_service.create_lot(data)
    if new_id:
        return jsonify({"message": "Lot created successfully", "id": new_id}), 201
    return jsonify({"error": "Invalid data provided"}), 400

# 3. Оновлення даних у таблиці (PUT)
@parking_bp.route('/<int:lot_id>', methods=['PUT'])
def update_lot(lot_id):
    data = request.get_json()
    if parking_service.update_lot(lot_id, data):
        return jsonify({"message": f"Lot {lot_id} updated successfully"}), 200
    return jsonify({"error": "Lot not found or no changes made"}), 404

# 4. Видалення даних з таблиці (DELETE)
@parking_bp.route('/<int:lot_id>', methods=['DELETE'])
def delete_lot(lot_id):
    if parking_service.delete_lot(lot_id):
        return jsonify({"message": f"Lot {lot_id} deleted successfully"}), 200
    return jsonify({"error": "Lot not found"}), 404

# 5. Вивід даних зі сторони зв'язку M:1 (Вивести парковку та усі її паркомісця)
@parking_bp.route('/<int:lot_id>/spaces', methods=['GET'])
def get_lot_details(lot_id):
    lot_details = parking_service.get_lot_with_spaces(lot_id)
    if lot_details:
        return jsonify(lot_details), 200
    return jsonify({"error": "Parking Lot not found"}), 404
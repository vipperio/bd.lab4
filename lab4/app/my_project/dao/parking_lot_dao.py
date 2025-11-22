# lab4/app/my_project/dao/parking_lot_dao.py
# ВИПРАВЛЕНО: Відносний імпорт до sibling-папок (utils та domain)
from ..utils.db_connector import DBConnector
from ..domain.parking_lot import ParkingLot

class ParkingLotDAO:
# ... (решта коду залишається без змін)
    def __init__(self):
        self.connector = DBConnector()

    def get_all(self):
        """Вивід даних з таблиці."""
        conn = self.connector.connect()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Parking_Lot;")
        results = [ParkingLot(**row).to_dict() for row in cursor.fetchall()]
        cursor.close()
        return results

    def create(self, data):
        """Вставка даних у таблицю."""
        conn = self.connector.connect()
        cursor = conn.cursor()
        sql = "INSERT INTO Parking_Lot (address, trade_network, total_spaces) VALUES (%s, %s, %s);"
        cursor.execute(sql, (data['address'], data['trade_network'], data['total_spaces']))
        conn.commit()
        last_id = cursor.lastrowid
        cursor.close()
        return last_id

    def update(self, parking_id, data):
        """Оновлення даних у таблиці."""
        conn = self.connector.connect()
        cursor = conn.cursor()
        sql = "UPDATE Parking_Lot SET address=%s, trade_network=%s, total_spaces=%s WHERE parking_id=%s;"
        cursor.execute(sql, (data['address'], data['trade_network'], data['total_spaces'], parking_id))
        conn.commit()
        affected_rows = cursor.rowcount
        cursor.close()
        return affected_rows > 0

    def delete(self, parking_id):
        """Видалення даних з таблиці."""
        conn = self.connector.connect()
        cursor = conn.cursor()
        sql = "DELETE FROM Parking_Lot WHERE parking_id=%s;"
        cursor.execute(sql, (parking_id,))
        conn.commit()
        affected_rows = cursor.rowcount
        cursor.close()
        return affected_rows > 0

    # ВИВІД ДАНИХ ЗІ СТОРОНИ ЗВ'ЯЗКУ M:1 (Наприклад, для кожної парковки вивести усі паркомісця)
    def get_spaces_by_lot(self, parking_id):
        """Виводить усі паркомісця для заданої парковки (Parking_Lot -> Parking_Space)."""
        conn = self.connector.connect()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT ps.space_id, ps.space_number, ps.is_handicapped 
            FROM Parking_Space ps
            WHERE ps.parking_id = %s;
        """
        cursor.execute(sql, (parking_id,))
        results = cursor.fetchall()
        cursor.close()
        return results
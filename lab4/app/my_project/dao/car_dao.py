# lab4/app/my_project/dao/car_dao.py
from ..utils.db_connector import DBConnector 
from ..domain.car import Car 
# Примітка: Вам потрібно створити domain/car.py та domain/car.py

class CarDAO:
    def __init__(self):
        self.connector = DBConnector()

    def get_cars_by_card(self, card_number):
        """Виводить усі автомобілі, які використовували конкретну картку (M:M)."""
        conn = self.connector.connect()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT DISTINCT
                c.car_plate, c.car_brand, c.car_model
            FROM Car c
            JOIN Parking_Event pe ON c.car_plate = pe.car_plate
            WHERE pe.card_number = %s;
        """
        cursor.execute(sql, (card_number,))
        results = cursor.fetchall()
        cursor.close()
        return results
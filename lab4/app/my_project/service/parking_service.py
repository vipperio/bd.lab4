# lab4/app/my_project/service/parking_service.py
from ..dao.parking_lot_dao import ParkingLotDAO
from ..dao.car_dao import CarDAO # Імпортуйте новий DAO

class ParkingService:
    # ... (існуючий код)

    def __init__(self):
        self.lot_dao = ParkingLotDAO()
        self.car_dao = CarDAO() # Додайте CarDAO

    # Новий метод M:M
    def get_card_usage(self, card_number):
        # Тут можна перевірити, чи існує картка
        cars = self.car_dao.get_cars_by_card(card_number)
        return {
            "card_number": card_number,
            "used_by_cars": cars,
            "count": len(cars)
        }
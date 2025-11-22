class ParkingLot:
    """Модель для таблиці Parking_Lot."""
    def __init__(self, parking_id, address, trade_network, total_spaces):
        self.parking_id = parking_id
        self.address = address
        self.trade_network = trade_network
        self.total_spaces = total_spaces
    
    def to_dict(self):
        """Конвертує об'єкт в словник для відповіді API."""
        return {
            "parking_id": self.parking_id,
            "address": self.address,
            "trade_network": self.trade_network,
            "total_spaces": self.total_spaces
        }
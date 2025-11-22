# lab4/app/my_project/utils/db_connector.py
import mysql.connector

# АЛЬТЕРНАТИВНЕ ВИПРАВЛЕННЯ: Якщо 'app' є в PYTHONPATH, звертаємося абсолютно:
from app.config.config import DB_CONFIG 

class DBConnector:
# ...
# ... (решта коду залишається без змін)
    """Клас для встановлення та управління з'єднанням з MySQL."""
    def __init__(self):
        self.connection = None

    def connect(self):
        """Встановлює з'єднання з БД."""
        if not self.connection or not self.connection.is_connected():
            try:
                self.connection = mysql.connector.connect(**DB_CONFIG)
                print("Успішне підключення до MySQL!")
            except mysql.connector.Error as err:
                print(f"Помилка підключення до MySQL: {err}")
                self.connection = None
        return self.connection

    def close(self):
        """Закриває з'єднання."""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("З'єднання з MySQL закрито.")

# Налаштування у app/config/config.py
DB_CONFIG = {
    'user': 'root', 
    'password': 'YOUR_PASSWORD', # Змініть на свій пароль
    'host': '127.0.0.1',
    'database': 'smartparkingdb'
}
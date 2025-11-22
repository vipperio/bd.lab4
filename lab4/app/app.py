# lab4/app/app.py
from flask import Flask

# ВИПРАВЛЕНО: Використовуємо абсолютний імпорт, оскільки 'app' тепер у PYTHONPATH
from app.my_project.controller.parking_controller import parking_bp 
# ...
# Тут потрібно імпортувати інші контролери (наприклад, car_bp, user_bp)

app = Flask(__name__)
# ... (решта коду залишається без змін)

# Реєстрація Blueprint-контролера
app.register_blueprint(parking_bp)

@app.route('/')
def index():
    return "Smart Parking API is running."

if __name__ == '__main__':
    # Рекомендується встановити залежності: pip install flask mysql-connector-python
    app.run(debug=True, port=5000)
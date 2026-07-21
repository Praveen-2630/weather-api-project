import sys
import requests
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel,
    QLineEdit, QPushButton, QVBoxLayout
)
from PyQt5.QtCore import Qt


class WeatherApp(QWidget):

    def __init__(self):
        super().__init__()

        self.city_label = QLabel("Enter City Name:", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Weather", self)
        self.temperature_label = QLabel("70°F", self)
        self.emoji_label = QLabel("☀️", self)
        self.description_label = QLabel("Sunny", self)

        self.initUI()

    def initUI(self):
        self.setWindowTitle("🌦️ Weather App")
        self.setGeometry(300, 100, 600, 650)
        self.setMinimumSize(500, 600)

        vbox = QVBoxLayout()
        vbox.setSpacing(20)
        vbox.setContentsMargins(30, 30, 30, 30)

        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        self.setStyleSheet("""
            QWidget {
                background-color: #E3F2FD;
            }

            QLabel {
                color: #1A237E;
                font-family: Calibri;
            }

            QLabel#city_label {
                font-size: 30px;
                font-weight: bold;
            }

            QLineEdit#city_input {
                font-size: 24px;
                padding: 10px;
                border: 2px solid #1976D2;
                border-radius: 10px;
                background: white;
            }

            QPushButton#get_weather_button {
                font-size: 24px;
                font-weight: bold;
                color: white;
                background-color: #1976D2;
                border-radius: 10px;
                padding: 10px;
            }

            QPushButton#get_weather_button:hover {
                background-color: #1565C0;
            }

            QLabel#temperature_label {
                font-size: 70px;
                font-weight: bold;
                color: #D84315;
            }

            QLabel#emoji_label {
                font-size: 90px;
                font-family: "Segoe UI Emoji";
            }

            QLabel#description_label {
                font-size: 28px;
                font-style: italic;
            }
        """)

        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        api_key = "8047e87415d5e92c4b140c7848aee1d0"
        city = self.city_input.text().strip()

        if city == "":
            self.display_error("Please enter a city name.")
            return

        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}&appid={api_key}&units=imperial"
        )

        try:
            response = requests.get(url, timeout=10)
            data = response.json()

            if response.status_code == 200:
                self.display_weather(data)
            else:
                self.display_error(data.get("message", "City not found"))

        except requests.exceptions.ConnectionError:
            self.display_error("Connection Error\nCheck your internet connection.")

        except requests.exceptions.Timeout:
            self.display_error("Timeout Error\nThe request timed out.")

        except requests.exceptions.TooManyRedirects:
            self.display_error("Too Many Redirects")

        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Request Error\n{req_error}")

    def display_error(self, message):
        self.temperature_label.setText("")
        self.emoji_label.setText("❌")
        self.description_label.setText(message)

    def display_weather(self, data):
        temperature = data["main"]["temp"]
        description = data["weather"][0]["description"]
        weather_id = data["weather"][0]["id"]

        self.temperature_label.setText(f"{temperature:.1f}°F")
        self.description_label.setText(description.title())
        self.emoji_label.setText(self.get_weather_emoji(weather_id))

    def get_weather_emoji(self, weather_id):
        if 200 <= weather_id <= 232:
            return "⛈️"
        elif 300 <= weather_id <= 321:
            return "🌦️"
        elif 500 <= weather_id <= 531:
            return "🌧️"
        elif 600 <= weather_id <= 622:
            return "❄️"
        elif 701 <= weather_id <= 781:
            return "🌫️"
        elif weather_id == 800:
            return "☀️"
        elif 801 <= weather_id <= 804:
            return "☁️"
        else:
            return "🌍"


if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec())
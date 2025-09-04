from PyQt5.QtWidgets import (QApplication, QMainWindow, QLabel,QWidget,
                             QVBoxLayout ,QPushButton,QLineEdit)  
from PyQt5.QtCore import Qt
import requests
import sys

class weatherapp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label=QLabel("Enter City Name:",self)
        self.city_input=QLineEdit(self)
        self.city_input.setGeometry(100, 100, 400, 40)
        self.city_input.setPlaceholderText("Enter city name")
        self.get_weather_button=QPushButton("Get Weather",self)
        self.temprature_label=QLabel("",self)
        self.emoji_label=QLabel("",self)
        self.description_label=QLabel("",self)
        self.initui()
        
    def initui(self):
        self.setWindowTitle("Weather App")
        vbox=QVBoxLayout()
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temprature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)
        self.setLayout(vbox)
        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temprature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)
        
        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temprature_label.setObjectName("temprature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")
        
        self.setStyleSheet("""

            QLabel,QPushButton{
                font-family: 'calibri';
                
                }
            QWidget{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 #74ebd5, stop:1 #ACB6E5);
                }
            #city_label{
                font-size: 40px;
                font_style:italic;
                }
            #city_input{
                font-size: 40px;
                }
            #get_weather_button{
                font-size: 30px;
                font-weight:bold;
                padding:10px;
                background-color:#4CAF50;
                margin-top:50px;
                }
            #temprature_label{
                font-size: 100px;
                }
            #emoji_label{
                font-size: 100px;
                font-faimily: 'Segoe UI Emoji';
                }
            #description_label{
                font-size: 50px;
                }
                
                """)
        self.get_weather_button.clicked.connect(self.get_weather)
        
    
    def get_weather(self):
        api_key="bfc528e597f534c587e8802ee4fa32c9"  # Replace with your actual API key
        city=self.city_input.text()
        url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
        
        try:
            response=requests.get(url)
            response.raise_for_status()
            data=response.json()
            
            if data["cod"]==200:
                self.display_weather(data)
                
        except requests.exceptions.HTTPError:
            match response.status_code:
                case 400:
                    self.display_error("Bad Request")
                case 401:
                    self.display_error("Unauthorized: Invalid API Key")
                case 402:
                    self.display_error("Payment Required")
                case 403:
                    self.display_error("Forbidden: Access Denied")
                case 404:
                    self.display_error("City Not Found")
                case 500:
                    self.display_error("Internal Server Error")
                case 501:
                    self.display_error("Not Implemented")
                case 502:
                    self.display_error("Bad Gateway")
                case 503:
                    self.display_error("Service Unavailable")
                case 504:
                    self.display_error("Gateway Timeout")
                case 505:
                    self.display_error("HTTP Version Not Supported")
                case _:
                    self.display_error("An error occurred")
        except requests.exceptions.ConnectionError:
            self.display_error("Network Error: Please check your connection")
        except requests.exceptions.Timeout:
            self.display_error("Request Timed Out")
        except requests.exceptions.RequestException:
            self.display_error("An error occurred while fetching data")
        
        
    def display_error(self,message):
        self.temprature_label.setText(message)
        self.temprature_label.setStyleSheet("font-size:40px")
        self.emoji_label.clear()
        self.description_label.clear()
        
        
        
    
    def display_weather(self,data):
        self.temprature_label.setStyleSheet("font-size:40px")
        temp_k=data["main"]["temp"]
        temp_c=temp_k-273.15
        self.temprature_label.setText(f"{temp_c:.0f}°C")
        weather_id=data["weather"][0]["id"]
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        weather_description=data["weather"][0]["description"]
        self.description_label.setText(weather_description)
        
    @staticmethod
    def get_weather_emoji(weather_id):
        if 200<=weather_id<=232:
            return "⛈️"
        elif 300<=weather_id<=321:
            return "🌦️"
        elif 500<=weather_id<=531:
            return "🌧️"
        elif 600<=weather_id<=622:
            return "❄️"
        elif 701<=weather_id<=781:
            return "🌫️"
        elif weather_id==800:
            return "☀️"
        elif 801<=weather_id<=804:
            return "☁️"
        else:
            return "🌈"
        
        
         
if __name__=="__main__":
    app=QApplication(sys.argv)
    weatherapp=weatherapp()
    weatherapp.show()
    sys.exit(app.exec_())
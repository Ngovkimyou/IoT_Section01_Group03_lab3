# Lab 3:  BMP280 Sensor with ESP32 (MicroPython)

This project is used BMP280 with buil-in MicroPython to automatically detect temperature and pressure out in the atmosphere. The data can be assigned at random and sent to a web dashboard to display the value updated in a certail intervals.
<br><br>

## Equipment
- **Hardware:**
  - ESP32 or ESP8266 microcontroller  
  - BMP280 sensor module  
  - Jumper wires  

- **Software:**
  - [Thonny IDE](https://thonny.org/)  
  - MicroPython firmware installed on ESP32  
  - `bmp280.py` driver uploaded to the board  (You can find the library in the Lab3 and save it in Micropython)
<br><br>

## Wiring
| BMP280 Pin | ESP32 Pin |
|-------------|------------|
| **VCC** | 3.3 V |
| **GND** | GND |
| **SCL** | GPIO 22 |
| **SDA** | GPIO 21 |

> ⚠️ Some BMP280 modules (e.g., **GY-BMP280**) include a voltage regulator and can accept **5 V**.  
> The original Bosch BMP280 chip itself supports only **3.3 V** logic.

<br>
<p align="center">
    <img src="bmp280.png" alt="Wiring Diagram"><br>
    <em>Wiring Diagram</em>
</p>
<br>

## Setup Instrucitons
```python
SSID = "Your WiFi's name"
PASSWORD = "Your WiFi's password"
```
- Go to [ThingsBoard.cloud](https://thingsboard.cloud/)
- Create an accout
- After registration, stores the provided token
- Tap the top-left bar -> Entities -> Devices
- At the top click on the plus symbol to create a new device
- Insert your token
- Go to Dashboard inside the bar menu. The random values will be sent there

## Usage
1. Connect to Wi-Fi  
2. Connect securely to **ThingsBoard Cloud** using MQTT 
3. Inside your Dashboard on ThingsBoard.cloud, create your preferenced styles of objects and set its key value to match yours inside Thonny 
4. Run the code in your Thonny, then the values will be published at random every 5 seconds  
5. Those values will be sent and displayed on ThingsBoard dashboard

You can monitor your device in the **ThingsBoard Web Dashboard** under **Latest Telemetry**.
<br><br>

## Demo
https://drive.google.com/file/d/1AVwDVjiekiOELvLj7EXZB4Ea9hldg97U/view?usp=drive_link
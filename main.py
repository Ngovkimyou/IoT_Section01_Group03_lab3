# main.py — TB Cloud MQTT (1883) publish random 10..20
import network, time, json, random
from umqtt.simple import MQTTClient
from machine import Pin, I2C
from bmp280 import BMP280
import time

SSID="Robotic WIFI"; PASS="rbtWIFI@2025"

TB_HOST = "mqtt.thingsboard.cloud"
TB_PORT = 1883
TB_TOKEN = b"oacskwnk7v3wncyrz7q3"
TOPIC   = b"v1/devices/me/telemetry"

i2c = I2C(0, scl=Pin(22), sda=Pin(21))
bmp = BMP280(i2c, addr=0x76)

# Wi-Fi
w = network.WLAN(network.STA_IF); w.active(True)
if not w.isconnected():
    w.connect(SSID, PASS)
    t = time.ticks_ms()
    while not w.isconnected():
        if time.ticks_diff(time.ticks_ms(), t) > 15000: raise RuntimeError("Wi-Fi timeout")
        time.sleep(0.2)
print("Wi-Fi:", w.ifconfig())

# MQTT (username = token, password empty)
c = MQTTClient(b"esp32-tb", TB_HOST, port=TB_PORT, user=TB_TOKEN, password=b"", keepalive=30, ssl=False)
c.connect()
print("Connected to", TB_HOST, ":", TB_PORT)

while True:
    print("Temperature (°C):", bmp.temperature)
    print("Pressure (hPa):", bmp.pressure / 100)
    print("Altitude (m):", bmp.altitude)
    print("------------------")
    
    # 👇 Send data to ThingsBoard
    payload = json.dumps({
        "temperature": bmp.temperature,
        "pressure": bmp.pressure / 100,
        "altitude": bmp.altitude
    })
    c.publish(TOPIC, payload)
    time.sleep(2)


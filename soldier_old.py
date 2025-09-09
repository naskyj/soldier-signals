import random
import socket
import threading
import json
import numpy as np
import time
from Crypto.Cipher import AES
import base64

class Soldier:
    def __init__(self, name, base_station_ip, base_station_port, key):
        self.name = name
        self.heart_rate_readings = []
        self.respiration_rate_readings = []
        self.SpO2_readings = []
        self.location = (random.uniform(-10, 10), random.uniform(-10, 10))  # Random initial location
        self.base_station_ip = base_station_ip
        self.base_station_port = base_station_port
        self.key = key

    def generate_vitals(self, num_readings):
        for _ in range(num_readings):
            self.heart_rate_readings.append(70 + random.randint(-5, 10))
            self.respiration_rate_readings.append(15 + random.randint(-2, 3))
            self.SpO2_readings.append(98)

    def get_average_vitals(self):
        avg_heart_rate = np.mean(self.heart_rate_readings)
        avg_respiration_rate = np.mean(self.respiration_rate_readings)
        avg_SpO2 = np.mean(self.SpO2_readings)
        return [avg_heart_rate, avg_respiration_rate, avg_SpO2]

    def get_state(self, model):
        features = self.get_average_vitals()
        prediction = model.predict(features)
        return prediction

    def encrypt_data(self, data):
        cipher = AES.new(self.key, AES.MODE_EAX)
        nonce = cipher.nonce
        ciphertext, tag = cipher.encrypt_and_digest(data.encode('utf-8'))
        return base64.b64encode(nonce + ciphertext).decode('utf-8')

    def send_data(self, data):
        encrypted_data = self.encrypt_data(json.dumps(data))
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((self.base_station_ip, self.base_station_port))
            s.sendall(encrypted_data.encode('utf-8'))

    def update_location(self):
        self.location = (random.uniform(-10, 10), random.uniform(-10, 10))

    def share_state(self, model):
        state = self.get_state(model)
        data = {
            'name': self.name,
            'location': self.location,
            'state': state
        }
        self.send_data(data)
        if state in ["stressed", "fatigued"]:
            print(f"Alert: {self.name} is {state}")

    def log_data(self):
        with open(f'{self.name}_data.log', 'a') as log_file:
            log_file.write(f"{time.ctime()} - {self.heart_rate_readings}, {self.respiration_rate_readings}, {self.SpO2_readings}\n")

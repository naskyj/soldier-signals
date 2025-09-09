import random
import socket
import json
import threading
import time
import utils

class Soldier:
    def __init__(self, name, base_station_ip, base_station_port, key, port):
        self.name = name
        self.base_station_ip = base_station_ip
        self.base_station_port = base_station_port
        self.key = key
        self.port = port
        self.heart_rate_readings = []
        self.respiration_rate_readings = []
        self.SpO2_readings = []
        self.location = [0, 0]
        self.other_soldiers = {}
        self.server_socket = None
        self.server_thread = threading.Thread(target=self.start_server)
        self.server_thread.start()

    def start_server(self):
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.bind(('0.0.0.0', self.port))
        self.server_socket.listen()
        print(f"Soldier {self.name} listening on port {self.port}")
        try:
            while True:
                conn, addr = self.server_socket.accept()
                threading.Thread(target=self.handle_connection, args=(conn, addr)).start()
        except Exception as e:
            print(f"Server stopped: {e}")

    def stop_server(self):
        if self.server_socket:
            self.server_socket.close()
            print(f"Soldier {self.name} stopped server on port {self.port}")

    def handle_connection(self, conn, addr):
        with conn:
            data = conn.recv(1024)
            if data:
                decrypted_data = utils.decrypt_data(self.key, data.decode('utf-8'))
                soldier_data = json.loads(decrypted_data)
                name = soldier_data['name']
                if name in self.other_soldiers:
                    self.other_soldiers[name].update({
                        'location': soldier_data.get('location', self.other_soldiers[name].get('location')),
                        'state': soldier_data.get('state', self.other_soldiers[name].get('state')),
                        'vitals': soldier_data.get('vitals', self.other_soldiers[name].get('vitals'))
                    })
                
                # Print received data
                print(f"*************** {self.name} received data ***************")
                print(f"From Soldier: {soldier_data['name']}")
                print(f"Location: {soldier_data.get('location', 'N/A')}")
                print(f"State: {soldier_data.get('state', 'N/A')}")
                print("**********************************************")

    def generate_vitals(self, num_readings):
        for _ in range(num_readings):
            self.heart_rate_readings.append(70 + random.randint(-5, 10))
            self.respiration_rate_readings.append(15 + random.randint(-2, 3))
            self.SpO2_readings.append(98)

    def get_average_vitals(self):
        avg_heart_rate = sum(self.heart_rate_readings) / len(self.heart_rate_readings)
        avg_respiration_rate = sum(self.respiration_rate_readings) / len(self.respiration_rate_readings)
        avg_SpO2 = sum(self.SpO2_readings) / len(self.SpO2_readings)
        return [avg_heart_rate, avg_respiration_rate, avg_SpO2]

    def get_state(self, model):
        features = self.get_average_vitals()
        prediction = model.predict(features)
        return prediction

    def update_location(self):
        self.location[0] += random.uniform(-5, 5)
        self.location[1] += random.uniform(-5, 5)

    def send_data(self, data, ip, port, retries=5, delay=2):
        encrypted_data = utils.encrypt_data(self.key, json.dumps(data))
        for _ in range(retries):
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.connect((ip, port))
                    s.sendall(encrypted_data.encode('utf-8'))
                    return
            except socket.error as e:
                print(f"Connection failed for {self.name} to {ip}:{port}, retrying in {delay} seconds...")
                time.sleep(delay)
        print(f"Failed to connect after {retries} attempts")

    def share_state(self, model):
        try:
            state = self.get_state(model)
            data = {
                "name": self.name,
                "location": self.location,
                "state": state,
                "vitals": self.get_average_vitals()
            }
            # Send data to base station
            self.send_data(data, self.base_station_ip, self.base_station_port)

            # Send data to other soldiers
            for soldier_name, soldier_info in self.other_soldiers.items():
                if 'ip' in soldier_info and 'port' in soldier_info:
                    self.send_data({
                        "name": self.name,
                        "location": self.location,
                        "state": state
                    }, soldier_info['ip'], soldier_info['port'])
                else:
                    print(f"Error in sharing state for {self.name}: 'ip' or 'port' not found for {soldier_name}")

        except Exception as e:
            print(f"Error in sharing state for {self.name}: {e}")

    def get_other_soldiers_vitals(self):
        vitals_data = {}
        for soldier_name, soldier_info in self.other_soldiers.items():
            vitals_data[soldier_name] = {
                'location': soldier_info.get('location', 'Unknown'),
                'state': soldier_info.get('state', 'Unknown'),
                'vitals': soldier_info.get('vitals', 'Unknown'),
                'name': soldier_info.get('name', 'Unknown')
            }
        return vitals_data
    def log_data(self):
        #implement logging if needed
        pass


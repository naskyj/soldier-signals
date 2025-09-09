import socket
import threading
import json
from Crypto.Cipher import AES
import base64
import utils

class BaseStation:
    def __init__(self, ip, port, key):
        self.ip = ip
        self.port = port
        self.key = key
        self.soldiers_data = {}
        self.server_socket = None
        self.server_thread = threading.Thread(target=self.start_server)
        self.server_thread.start()

    def start_server(self):
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.bind((self.ip, self.port))
        self.server_socket.listen()
        print(f"Base station listening on {self.ip}:{self.port}")
        try:
            while True:
                conn, addr = self.server_socket.accept()
                threading.Thread(target=self.handle_connection, args=(conn, addr)).start()
        except Exception as e:
            print(f"Server stopped: {e}")

    def stop_server(self):
        if self.server_socket:
            self.server_socket.close()
            print(f"Base station stopped server on port {self.port}")

    def handle_connection(self, conn, addr):
        with conn:
            data = conn.recv(1024)
            if data:
                decrypted_data = utils.decrypt_data(self.key, data.decode('utf-8'))
                soldier_data = json.loads(decrypted_data)
                self.soldiers_data[soldier_data['name']] = soldier_data

import random
import socket
import threading
import json
import numpy as np
import time
from Crypto.Cipher import AES
import base64


class BaseStation:
    def __init__(self, ip, port, key):
        self.ip = ip
        self.port = port
        self.soldier_states = {}
        self.key = key

    def start_server(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind((self.ip, self.port))
            s.listen()
            print(f"Base station listening on {self.ip}:{self.port}")
            while True:
                conn, addr = s.accept()
                threading.Thread(target=self.handle_connection, args=(conn, addr)).start()

    def decrypt_data(self, encrypted_data):
        data = base64.b64decode(encrypted_data)
        nonce = data[:16]
        ciphertext = data[16:]
        cipher = AES.new(self.key, AES.MODE_EAX, nonce=nonce)
        plaintext = cipher.decrypt(ciphertext)
        return plaintext.decode('utf-8')

    def handle_connection(self, conn, addr):
        with conn:
            print(f"Connected by {addr}")
            data = conn.recv(1024)
            if data:
                decrypted_data = self.decrypt_data(data.decode('utf-8'))
                soldier_data = json.loads(decrypted_data)
                self.update_soldier_state(soldier_data)

    def update_soldier_state(self, data):
        name = data['name']
        self.soldier_states[name] = data
        print(f"Updated state of {name}: {data}")

    def get_soldier_states(self):
        return self.soldier_states

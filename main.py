import threading
from base_station import BaseStation
from soldier import Soldier
from ml_model import MLModel
from gui import GUI
import time
import signal
import sys

def run_base_station(ip, port, key):
    base_station = BaseStation(ip, port, key)
    return base_station

def run_soldier(name, base_station_ip, base_station_port, model, key, port, other_soldiers):
    soldier = Soldier(name, base_station_ip, base_station_port, key, port)
    soldier.other_soldiers = {k: {'ip': v['ip'], 'port': v['port']} for k, v in other_soldiers.items() if k != name}
    soldier.generate_vitals(10)
    while True:
        soldier.update_location()
        soldier.share_state(model)
        soldier.log_data()
        time.sleep(5)


def signal_handler(sig, frame):
    print('Stopping servers...')
    base_station.stop_server()
    for soldier in soldiers:
        soldier.stop_server()
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)

if __name__ == "__main__":
    base_station_ip = '127.0.0.1'
    base_station_port = 65432
    key = b'Sixteen byte key'

    # Start base station server
    base_station = run_base_station(base_station_ip, base_station_port, key)

  
    soldiers_info = {
        "Soldier1": {"ip": "127.0.0.1", "port": 65433},
        "Soldier2": {"ip": "127.0.0.1", "port": 65434},
        "Soldier3": {"ip": "127.0.0.1", "port": 65435},
        "Soldier4": {"ip": "127.0.0.1", "port": 65436}
    }

    # Create soldier instances
    soldiers = []
    model = MLModel()
    for name, info in soldiers_info.items():
        soldier = Soldier(name, base_station_ip, base_station_port, key, info['port'])
        soldiers.append(soldier)
        threading.Thread(target=run_soldier, args=(name, base_station_ip, base_station_port, model, key, info['port'], soldiers_info)).start()
        
    gui = GUI(base_station)
    gui.run()


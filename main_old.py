from ml_model import MLModel
from soldier import Soldier
from base_station import BaseStation
from gui import GUI
import threading
import time


def run_base_station(ip, port, key):
    base_station = BaseStation(ip, port, key)
    threading.Thread(target=base_station.start_server).start()
    return base_station

def run_soldier(name, base_station_ip, base_station_port, model, key):
    soldier = Soldier(name, base_station_ip, base_station_port, key)
    soldier.generate_vitals(10)
    while True:
        soldier.update_location()
        soldier.share_state(model)
        soldier.log_data()
        time.sleep(5)  # Send data every 5 seconds

if __name__ == "__main__":
    base_station_ip = '127.0.0.1'
    base_station_port = 65432
    key = b'Sixteen byte key'  

    # Start base station server in a separate thread
    base_station = run_base_station(base_station_ip, base_station_port, key)

    # Start soldiers in separate threads
    model = MLModel()
    threading.Thread(target=run_soldier, args=("Soldier1", base_station_ip, base_station_port, model, key)).start()
    threading.Thread(target=run_soldier, args=("Soldier2", base_station_ip, base_station_port, model, key)).start()
    threading.Thread(target=run_soldier, args=("Soldier3", base_station_ip, base_station_port, model, key)).start()
    threading.Thread(target=run_soldier, args=("Soldier4", base_station_ip, base_station_port, model, key)).start()

    # Start the GUI on the main thread
    gui = GUI(base_station)
    gui.run()


# Soldier Signals Monitoring System

A distributed real-time monitoring system that simulates military personnel tracking with encrypted communication, vital signs monitoring, and a graphical user interface.

## 🎯 Project Overview

This system demonstrates a multi-agent architecture where soldiers continuously monitor their vital signs, share encrypted data with a base station and other soldiers, and display real-time status through a GUI. The project showcases networking, encryption, machine learning integration, and GUI development.

## 🏗️ Architecture

The system consists of four main components:

### 1. **Base Station** (`base_station.py`)
- Central command center that receives and stores data from all soldiers
- Runs a TCP server to accept encrypted connections
- Maintains a database of all soldier states and vitals

### 2. **Soldier Agents** (`soldier.py`)
- Individual soldier entities that simulate vital signs monitoring
- Each soldier runs their own TCP server for peer-to-peer communication
- Continuously updates location and shares encrypted state data
- Implements retry logic for robust network communication

### 3. **Machine Learning Model** (`ml_model.py`)
- Simple ML model that classifies soldier states as "normal" or "abnormal"
- Currently uses random classification (placeholder for real ML implementation)
- Processes vital signs data (heart rate, respiration, SpO2)

### 4. **Graphical User Interface** (`gui.py`)
- Real-time visualization of all soldiers on a battlefield map
- Color-coded soldier icons (blue=normal, red=abnormal)
- Displays location, state, and vital signs for each soldier
- Built with Tkinter for cross-platform compatibility

## 🔧 Technical Features

- **Encrypted Communication**: AES encryption for all data transmission
- **Multi-threading**: Concurrent server operations and GUI updates
- **Real-time Updates**: 5-second intervals for data sharing
- **Fault Tolerance**: Retry mechanisms for network failures
- **Modular Design**: Clean separation of concerns across components

## 📋 Prerequisites

- Python 3.7+
- Required packages:
  ```bash
  pip install pycryptodome
  ```

## 🚀 Installation & Usage

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd soldier_signals
   ```

2. **Install dependencies**:
   ```bash
   pip install pycryptodome
   ```

3. **Run the system**:
   ```bash
   python main.py
   ```

4. **View the GUI**: The application will open a window showing:
   - Real-time soldier positions on a battlefield map
   - Color-coded status indicators
   - Vital signs data in the right panel

## 🎮 How It Works

1. **System Initialization**:
   - Base station starts on port 65432
   - Four soldiers start on ports 65433-65436
   - Each soldier generates initial vital signs data

2. **Continuous Operation**:
   - Every 5 seconds, soldiers update their location
   - ML model analyzes vital signs and determines state
   - Encrypted data is sent to base station and other soldiers
   - GUI refreshes to show current status

3. **Data Flow**:
   ```
   Soldier → [Encrypt] → Base Station
   Soldier → [Encrypt] → Other Soldiers
   Base Station → GUI → Real-time Display
   ```

## 📊 Data Structure

Each soldier transmits:
- **Name**: Unique identifier
- **Location**: [x, y] coordinates
- **State**: "normal" or "abnormal" (ML prediction)
- **Vitals**: [heart_rate, respiration_rate, SpO2]

## 🔒 Security Features

- **AES Encryption**: All network communication is encrypted
- **EAX Mode**: Authenticated encryption for data integrity
- **Base64 Encoding**: Safe data transmission over TCP

## 🎨 GUI Features

- **Battlefield Visualization**: Real-time soldier positioning
- **Status Indicators**: Color-coded health status
- **Vital Signs Display**: Live monitoring of all soldiers
- **Responsive Layout**: Adapts to window resizing

## 🛠️ Configuration

Default settings in `main.py`:
- Base Station: `127.0.0.1:65432`
- Soldiers: `127.0.0.1:65433-65436`
- Update Interval: 5 seconds
- Encryption Key: 16-byte AES key

## 📁 Project Structure

```
soldier_signals/
├── main.py              # Main application entry point
├── base_station.py      # Base station server implementation
├── soldier.py           # Soldier agent implementation
├── ml_model.py          # Machine learning model
├── gui.py              # Graphical user interface
├── utils.py            # Encryption utilities
├── images/
│   └── soldier.png     # Soldier icon for GUI
└── README.md           # This file
```

## 🔮 Future Enhancements

- **Real ML Model**: Replace random classification with trained model
- **Database Storage**: Persistent data storage for historical analysis
- **Web Interface**: Browser-based monitoring dashboard
- **Alert System**: Notifications for abnormal states
- **Map Integration**: Real-world GPS coordinates
- **Performance Metrics**: System monitoring and analytics

## 🎓 Learning Outcomes

This project demonstrates:
- **Distributed Systems**: Multi-agent architecture
- **Network Programming**: TCP sockets and client-server communication
- **Cryptography**: Data encryption and secure transmission
- **GUI Development**: Real-time visualization with Tkinter
- **Concurrency**: Multi-threading and asynchronous operations
- **Software Architecture**: Modular design and separation of concerns

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

*Built with Python, Tkinter, and PyCryptodome*

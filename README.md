#  Packet Sniffer (CLI & GUI)

A simple packet capturing and analysis tool using [PyShark](https://github.com/KimiNewt/pyshark), with two interfaces:
- **GUI (Graphical User Interface)** for real-time packet display.
- **CLI (Command Line Interface)** for saving captured data to a CSV file.

---

##  Features
- Real-time packet capturing and display.
- Select the network interface for capturing.
- Support for **BPF Filters** (e.g., `tcp`, `udp`, `port 80`).
- Save captured packets to a `traffic.csv` file for later analysis.

---

##  Project Structure
```
project/
│
├── gui_sniffer.py     # GUI version
├── cli_sniffer.py     # CLI version
├── traffic.csv        # Example captured data
```

---

##  Requirements
Make sure you have the following installed:
- Python 3.7+
- [Wireshark](https://www.wireshark.org/) / tshark
- Required Python packages:
```bash
pip install pyshark pandas
```

---

##  Usage

### **1. GUI Version**
Run the graphical interface:
```bash
python gui_sniffer.py
```
- Select a network interface from the dropdown.
- (Optional) Enter a **BPF filter** (e.g., `tcp`).
- Click **Start Capture** to begin.

---

### **2. CLI Version**
Run the command-line version:
```bash
python cli_sniffer.py
```
- Captures 20 packets from the specified interface.
- Saves the results in `traffic.csv`.

---

##  Output Example (CLI)
```
time,protocol,src,dst
2025-08-13 12:00:01,TCP,192.168.1.10,142.250.180.14
2025-08-13 12:00:02,UDP,192.168.1.5,8.8.8.8
```

---

## ⚠ Notes
- You must have **tshark** installed and added to your system PATH.
- On some systems, capturing packets may require **administrator/root** privileges.

---

## License
This project is open-source and available under the MIT License.

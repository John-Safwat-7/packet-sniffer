import pyshark
import threading
import subprocess
import tkinter as tk
from tkinter import ttk
import asyncio

# جلب قائمة الـ interfaces من tshark
def get_interfaces():
    result = subprocess.run(["tshark", "-D"], capture_output=True, text=True)
    lines = result.stdout.strip().split("\n")
    interfaces = []
    for line in lines:
        if line.strip():
            idx, name = line.split(" ", 1)
            idx = idx.replace(".", "").strip()  # شيل النقطة
            interfaces.append(f"{idx}: {name.strip()}")
    return interfaces

# وظيفة التقاط الباكيتات
def capture_packets(interface_index, bpf_filter=None):
    try:
        asyncio.set_event_loop(asyncio.new_event_loop())
        print(f"Starting capture on interface: {interface_index} with filter: {bpf_filter}")
        capture = pyshark.LiveCapture(interface=interface_index, bpf_filter=bpf_filter)
        for packet in capture.sniff_continuously():
            try:
                time_str = packet.sniff_time.strftime("%Y-%m-%d %H:%M:%S.%f")
                protocol = packet.highest_layer
                if hasattr(packet, 'ip'):
                    src = packet.ip.src
                    dst = packet.ip.dst
                    output_text.insert(tk.END, f"{time_str} | {protocol} | {src} -> {dst}\n")
                else:
                    output_text.insert(tk.END, f"{time_str} | {protocol} | Non-IP packet\n")
                output_text.see(tk.END)
            except Exception as e:
                output_text.insert(tk.END, f"[Error] {e}\n")
    except Exception as e:
        output_text.insert(tk.END, f"[Capture Error] {e}\n")

# بدء الالتقاط
def start_capture():
    try:
        interface_index = interface_combo.get().split(":")[0].strip()
        filter_text = filter_entry.get().strip()
        t = threading.Thread(target=capture_packets, args=(interface_index, filter_text))
        t.daemon = True
        t.start()
    except Exception as e:
        output_text.insert(tk.END, f"[Start Error] {e}\n")

# واجهة المستخدم
root = tk.Tk()
root.title("Packet Sniffer")

tk.Label(root, text="اختر Interface:").pack()
interfaces = get_interfaces()
interface_combo = ttk.Combobox(root, values=interfaces, width=60)
interface_combo.pack()

tk.Label(root, text="BPF Filter (اختياري):").pack()
filter_entry = tk.Entry(root, width=60)
filter_entry.pack()

start_btn = tk.Button(root, text="ابدأ الالتقاط", command=start_capture)
start_btn.pack()

output_text = tk.Text(root, height=20, width=100)
output_text.pack()

root.mainloop()

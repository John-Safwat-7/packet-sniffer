import pyshark
import pandas as pn


interface_name="Wi-Fi"


packets_data =[]

print(f" Starting capture on interface: {interface_name}")


capture =pyshark.LiveCapture(interface=interface_name)


capture.sniff(packet_count=20)


print("[+] Capture complete. Packet:")

for packet in capture:
    try:
      packets_data.append({
                "time": packet.sniff_time,
                "protocol": packet.highest_layer,
                "src": packet.ip.src,
                "dst": packet.ip.dst
            })    
    except AttributeError:
         packets_data.append({
            "time": packet.sniff_time,
            "protocol": packet.highest_layer,
            "src": "N/A",
            "dst": "N/A"

        })
         
data=pn.DataFrame(packets_data)

data.to_csv("traffic.csv",index=False)

print("Packets data saved in traffic.csv.")
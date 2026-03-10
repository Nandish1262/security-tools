import socket
import sys
from datetime import datetime

target = input("Enter target IP: ").strip()

print(f"\nScanning {target}")
print(f"Started at: {datetime.now()}\n")
print("-" * 40)

open_ports = []

for port in range(1, 1025):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((target, port))
        if result == 0:
            print(f"[OPEN]  Port {port}")
            open_ports.append(port)
        sock.close()
    except KeyboardInterrupt:
        print("\nScan interrupted.")
        sys.exit()
    except socket.error:
        pass

print("-" * 40)
print(f"Scan complete. {len(open_ports)} open ports found.")

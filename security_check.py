import socket
import threading
from queue import Queue
from datetime import datetime

target = input("Target (IP/Domain): ")
start_port = int(input("Start Port: "))
end_port = int(input("End Port: "))

print(f"\n[+] Scanning {target} from port {start_port} to {end_port}")
print(f"[+] Time started: {datetime.now()}\n")

queue = Queue()
open_ports = []

# Port berisiko
dangerous_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    3389: "RDP"
}

def scan_port(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        result = s.connect_ex((target, port))
        if result == 0:
            try:
                banner = s.recv(1024).decode().strip()
            except:
                banner = "Unknown Service"

            status = f"[OPEN] Port {port}"
            
            if port in dangerous_ports:
                status += f" ⚠ ({dangerous_ports[port]})"

            print(status)
            print(f"      Service: {banner}\n")

            open_ports.append((port, banner))

        s.close()
    except:
        pass

def worker():
    while not queue.empty():
        port = queue.get()
        scan_port(port)
        queue.task_done()

# Isi queue
for port in range(start_port, end_port + 1):
    queue.put(port)

# Threading
thread_count = 50
threads = []

for _ in range(thread_count):
    t = threading.Thread(target=worker)
    t.start()
    threads.append(t)

queue.join()

# Save hasil
with open("scan_results.txt", "w") as f:
    for port, banner in open_ports:
        f.write(f"Port {port} - {banner}\n")

print(f"\n[+] Scan selesai: {datetime.now()}")
print(f"[+] Hasil disimpan di scan_results.txt")

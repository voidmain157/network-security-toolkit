import socket

target = input("Masukkan target: ")

for port in range(1, 1025):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((target, port))
    if result == 0:
        print(f"[OPEN] Port {port}")
    
    s.close()

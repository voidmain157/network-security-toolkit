import socket

domain = input("Masukkan domain: ")
ip = socket.gethostbyname(domain)

print(f"IP Address: {ip}")

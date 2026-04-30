import os

host = input("Masukkan host: ")
os.system(f"ping -c 4 {host}")

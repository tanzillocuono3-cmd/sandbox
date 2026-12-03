
import socket

HOST = "127.0.0.1"
PORT = 8000

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))
print(f"Connesso al server {HOST}:{PORT}")

while True:
    
    msg = input(">> ").strip()
    s.sendall(msg.encode())
    if msg.lower() == "exit":
        break   
    data = s.recv(4096)
    risposta = data.decode().strip()
    print(f"Server: {risposta}")
    if risposta.lower() == "exit":
        break
    if risposta == "":
        break

print("Chat chiusa")
s.close()



import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("127.0.0.1", 5000))

print("Connected to server!")

message = "Hello from client!"

client.sendall(message.encode())

data = client.recv(1024)

print("Server:", data.decode())

client.close()


import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("192.168.1.100", 5000))

print("Connected to server!")

while True:
    message = input("You: ")

    client.sendall(message.encode())

    data = client.recv(1024)

    print("Server:", data.decode())

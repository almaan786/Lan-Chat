
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("0.0.0.0", 5000))

server.listen()

print("Server is waiting for connections...")

conn, addr = server.accept()

print("Connected by:", addr)

data = conn.recv(1024)

print("Received:", data.decode())

reply = "Hello from server!"

conn.sendall(reply.encode())

conn.close()
server.close()

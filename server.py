
import socket
import threading

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("0.0.0.0", 5000))

server.listen()

print("Server is waiting for connections...")

conn, addr = server.accept()

print("Connected by:", addr)


def receive_messages():
    while True:
        data = conn.recv(1024)

        if not data:
            print("\nClient disconnected.")
            break

        print("\nClient:", data.decode())


def send_messages():
    while True:
        message = input("You: ")

        conn.sendall(message.encode())


receive_thread = threading.Thread(
    target=receive_messages,
    daemon=True
)

send_thread = threading.Thread(
    target=send_messages
)

receive_thread.start()
send_thread.start()

send_thread.join()

conn.close()
server.close()

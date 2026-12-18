
import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("192.168.1.100", 5000))

print("Connected to server!")


def receive_messages():
    while True:
        data = client.recv(1024)

        if not data:
            print("\nServer disconnected.")
            break

        print("\nServer:", data.decode())


def send_messages():
    while True:
        message = input("You: ")

        client.sendall(message.encode())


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

client.close()

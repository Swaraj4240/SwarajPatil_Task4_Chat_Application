import socket
import threading
from datetime import datetime

username = input("Enter your username: ")

HOST = '127.0.0.1'
PORT = 55555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))


def receive():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')

            if message == 'USERNAME':
                client.send(username.encode('utf-8'))
            else:
                print(message)

        except:
            print("Disconnected from server.")
            client.close()
            break


def write():
    while True:
        message_text = input()

        if message_text.lower() == "/quit":
            print("Leaving chat...")
            client.close()
            break

        # Add current time
        current_time = datetime.now().strftime("%H:%M:%S")

        message = f"[{current_time}] {username}: {message_text}"
        client.send(message.encode('utf-8'))


receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()
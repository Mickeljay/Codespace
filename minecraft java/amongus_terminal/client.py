import socket
import threading

HOST = input("Enter server IP (e.g. 127.0.0.1): ")
PORT = 3000
alias = input("Enter your name: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

def receive():
    while True:
        try:
            msg = client.recv(1024).decode('utf-8')
            if msg == 'ALIAS':
                client.send(alias.encode('utf-8'))
            else:
                print(msg)
        except:
            print("🚫 Disconnected.")
            client.close()
            break

def write():
    while True:
        message = input("")
        if message:
            client.send(f"{alias}: {message}".encode('utf-8'))

threading.Thread(target=receive).start()
threading.Thread(target=write).start()
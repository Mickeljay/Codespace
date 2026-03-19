import socket
import threading

HOST = "0.0.0.0"
PORT = 3000
clients = []
aliases = []

def broadcast(msg, _client=None):
    for c in clients:
        if c != _client:
            try:
                c.send(msg)
            except:
                pass

def handle_client(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message, _client=client)
        except:
            idx = clients.index(client)
            alias = aliases[idx]
            clients.remove(client)
            aliases.remove(alias)
            broadcast(f"{alias} has disconnected.".encode('utf-8'))
            client.close()
            break

def receive():
    server.listen()
    print(f"🟢 Hosting server on port {PORT}")
    while True:
        client, addr = server.accept()
        print(f"🔗 Connected: {addr}")
        client.send("ALIAS".encode('utf-8'))
        alias = client.recv(1024).decode('utf-8')
        aliases.append(alias)
        clients.append(client)
        broadcast(f"{alias} joined the game.".encode('utf-8'))
        client.send("🟢 You are connected!\n".encode('utf-8'))
        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))

receive()
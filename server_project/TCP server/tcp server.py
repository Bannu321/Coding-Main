import threading
import socket

host = "127.0.0.1" # localhost
port = 9999

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host,port))
server.listen()

clients = []
nick_names = []

## send message to every other clients in server
def Broadcast(message):
    for client in clients:
        client.send(message)

def Handel(client):
    while True:
        try:
            message = client.recv(1024)
            Broadcast(message)
        except:
            index = clients.index(client)
            clients.remove(index)
            client.close()
            nick_name = nick_names[index]
            Broadcast(f"{nick_name} left the chat".encode('utf-8'))
            nick_names.remove(nick_name)
            break

def Receive():
    while True:
        client , addr = server.accept()
        print(f"Connected with {str(addr)}")

        client.send("Nick".encode('utf-8'))

        nick_name = client.recv(1024).decode('utf-8')
        nick_names.append(nick_name)
        clients.append(client)

        print(f"Nickname of the client is {nick_name}")
        Broadcast(f"{nick_name} has joined the chat\n".encode('utf-8'))

        client.send("Connected to the server\n".encode("utf-8"))


        thread = threading.Thread(target=Handel,args= (client,))
        thread.start()

print("Server is listening....")
Receive()
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost",9999))

server.listen()

client, addr = server.accept()
# client.connect(("localhost",9999))

done = False

while not done:
    msg = client.recv(1024).decode('utf-8')
    if msg == '__quit()':
        done = True
    else:
        print(msg)
    client.send(input("Message: ").encode('utf-8'))

client.close()
server.close()
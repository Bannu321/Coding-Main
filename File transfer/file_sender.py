import os
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost",9999))

file = open("ultraiso-9-7-6-3860.exe", 'rb')
file_size = os.path.getsize("test case file.txt")
print(file_size)

client.send("recevived_execute.exe".encode())
print("done")
client.send(str(file_size).encode())
print("done")

data = file.read()
client.sendall(data)
print("done")
client.send(b"<END>") ## can be any tag string
print("done")

file.close()
client.close()
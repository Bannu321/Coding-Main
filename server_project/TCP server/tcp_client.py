import socket
import threading

nick_name = input("Choose a nick name : ")

client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
host = '127.0.0.1'
client.connect((host,9999))

def Recieve():
    while True:
        try:
            msg = client.recv(1024).decode('ascii')
            if msg == "Nick":
                client.send(nick_name.encode('ascii'))
            else:
                print(msg)

        except:
            print("An Error Occurred!!")
            client.close()
            break


def Write():
    while True:
        mssg = f"{nick_name}: {input("")}"
        client.send(mssg.encode('ascii'))
        if mssg == "exit()":
            client.close()

recv_thread = threading.Thread(target=Recieve)
write_thread = threading.Thread(target=Write)

recv_thread.start()
write_thread.start()
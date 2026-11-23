import socket
import os
server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind(('0.0.0.0',8080))
server.listen()
client,address=server.accept()
header = b''
while b"\n" not in header:
    header+=client.recv(1)
filename , file_size = header.decode().strip().split("|")
file_size = int(file_size)

file = open("test"+filename, "wb")

remaining = file_size
while remaining > 0:
    data = client.recv(min(1024,remaining))
    print(remaining)
    if not data :
        print("Connection lost")
        break

    file.write(data)
    remaining -= len(data)
file.close()
filename , file_size = header.decode().strip().split('|')
print(filename)
print(file_size)
if remaining != 0 :
    print("give file dont compleat!")
file.close()

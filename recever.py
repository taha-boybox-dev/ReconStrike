import socket
import tqdm

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 999))
server.listen()
client,addr = server.accept()
file_name = client.recv(1024).decode("utf-8")
print(file_name)
file_size = client.recv(1024).decode("utf-8")
print(file_size)

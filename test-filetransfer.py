
import socket
import os
from time import sleep
from requests.utils import select_proxy

filename = os.path.basename("/root/Desktop/ReconStrike/1745582786854.jpeg")
size = os.path.getsize("/root/Desktop/ReconStrike/1745582786854.jpeg")

header = f"{filename}|{size}\n"

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 8080))

# ارسال Header فقط یک بار
client.sendall(header.encode())

# باز کردن عکس به شکل باینری
with open("/root/Desktop/ReconStrike/1745582786854.jpeg", "rb") as f:

    while True:
        data = f.read(1024)
        if not data:
            break
        sleep(0.1)
        # ارسال مستقیم بایت‌های عکس
        client.sendall(data)

client.shutdown(socket.SHUT_WR)
client.close()

print("File sent successfully!")

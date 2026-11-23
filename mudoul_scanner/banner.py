import socket
class Banner():   
    def get_banner(HOST,PORT,timeout=5):
        try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(timeout)
                s.connect((HOST,PORT))
                s.sendall(b'HEAD / HTTP/1.0\r\n\r\n')
                banner = s.recv(1024).decode(errors='ignore').strip()
                s.close()
                return banner
            
        except Exception as e:
            print(f"[debug] {HOST}:{PORT} -> {type(e).__name__}: {e}")
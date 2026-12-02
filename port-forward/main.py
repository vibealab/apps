import sys
import socket
import threading

# python3 main.py 11434 192.168.1.1 11434
L = ("127.0.0.1", int(sys.argv[2]))
R = (sys.argv[3], int(sys.argv[4]))

def pipe(a, b):
    try:
        while d := a.recv(65536): b.sendall(d)
    except: pass
    finally: a.close(); b.close()

def handle(c):
    s = socket.create_connection(R)
    threading.Thread(target=pipe, args=(c, s), daemon=True).start()
    threading.Thread(target=pipe, args=(s, c), daemon=True).start()

srv = socket.socket()
srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
srv.bind(L)
srv.listen(64)
while True: threading.Thread(target=handle, args=(srv.accept()[0],), daemon=True).start()

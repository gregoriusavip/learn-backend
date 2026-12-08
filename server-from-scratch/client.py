import socket

HOST = "127.0.0.1"
PORT = 8080

with socket.create_connection((HOST, PORT), timeout=5) as sock:
    sock.sendall("Hello, server!".encode("utf-8"))
    reply = sock.recv(1024)

print("Received:", reply.decode("utf-8"))

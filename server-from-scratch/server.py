import socket

HOST = "127.0.0.1"  # only accept connections from this computer
PORT = 8080

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()  # Argument indicates the amount of connection it wont accept
    print(f"Listening on {HOST}:{PORT}")
    conn, address = server.accept()
    with conn:
        print("Connected by", address)
        conn.send(b"""HTTP/1.1 200 OK\r\n
Content-Type: application/json\r\n
Content-Length: 27\r\n
\r\n
{"status": "request valid"}
        """)
        # while True:
        # data = conn.recv(1024)
        # if not data:  # the client closed the connection
        #     break
        # conn.sendall(data)

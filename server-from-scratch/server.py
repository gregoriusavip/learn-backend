import socket

HOST = "127.0.0.1"  # only accept connections from this computer
PORT = 8080

GET_HTTP_RESPONSE_BODY = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Document Title</title>
</head>
<body>
<h1>Hello World!</h1>
</body>
</html>"""

body_bytes = GET_HTTP_RESPONSE_BODY.encode("utf-8")

GET_HTTP_RESPONSE_STATUS_LINE = "HTTP/1.1 200 OK\r\n"

GET_HTTP_RESPONSE_HEADERS = (
    "Date: Sat, 13 Jul 2024 00:00:00 GMT\r\n" f"Content-Length: {len(body_bytes)}\r\n"
)
GET_HTTP_RESPONSE_REPRESENTATION_HEADERS = "Content-Type: text/html; charset=utf-8\r\n"

GET_HTTP_RESPONSE = (
    GET_HTTP_RESPONSE_STATUS_LINE
    + GET_HTTP_RESPONSE_HEADERS
    + GET_HTTP_RESPONSE_REPRESENTATION_HEADERS
    + "\r\n"
    + GET_HTTP_RESPONSE_BODY
)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()  # Argument indicates the amount of connection it wont accept
    print(f"Listening on {HOST}:{PORT}")
    conn, address = server.accept()
    with conn:
        print("Connected by", address)
        while True:
            data = conn.recv(1024)
            if not data:  # the client closed the connection
                break
            # conn.sendall(data)
            conn.sendall(GET_HTTP_RESPONSE.encode("utf-8"))

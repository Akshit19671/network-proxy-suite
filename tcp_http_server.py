import socket
import threading

HOST = "127.0.0.1"
PORT = 8080

HTML_BODY = b"""<!doctype html>
<html>
  <head><title>Network Suite HTTP Server</title></head>
  <body>
    <h1>Python TCP/HTTP Web Server</h1>
    <p>Served directly over raw Python TCP sockets.</p>
  </body>
</html>
"""


def handle_client(conn: socket.socket, addr: tuple) -> None:
    try:
        request = conn.recv(4096).decode("utf-8", errors="ignore")
        first_line = request.splitlines()[0] if request else ""
        print(f"[TCP/HTTP] {addr} -> {first_line}")

        response = (
            b"HTTP/1.1 200 OK\r\n"
            b"Content-Type: text/html; charset=utf-8\r\n"
            + f"Content-Length: {len(HTML_BODY)}\r\n".encode()
            + b"Connection: close\r\n\r\n"
            + HTML_BODY
        )
        conn.sendall(response)
    finally:
        conn.close()


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(5)
        print(f"TCP/HTTP server listening on http://{HOST}:{PORT}")
        while True:
            conn, addr = server.accept()
            threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()


if __name__ == "__main__":
    main()

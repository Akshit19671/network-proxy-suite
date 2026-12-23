import socket
import threading
import time

PROXY_HOST = "127.0.0.1"
PROXY_PORT = 8888
TARGET_HOST = "127.0.0.1"
TARGET_PORT = 8080
CACHE_TTL = 30

cache: dict[str, tuple[float, bytes]] = {}
cache_lock = threading.Lock()


def handle_proxy(client_sock: socket.socket) -> None:
    try:
        raw_req = client_sock.recv(4096)
        if not raw_req:
            return
        first_line = raw_req.decode("utf-8", errors="ignore").splitlines()[0]
        now = time.time()

        with cache_lock:
            cached = cache.get(first_line)
            if cached and (now - cached[0]) < CACHE_TTL:
                print(f"[PROXY HIT] {first_line}")
                client_sock.sendall(cached[1])
                return

        print(f"[PROXY MISS] {first_line}")
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as upstream:
            upstream.connect((TARGET_HOST, TARGET_PORT))
            upstream.sendall(raw_req)
            chunks = []
            while True:
                data = upstream.recv(4096)
                if not data:
                    break
                chunks.append(data)
            full_response = b"".join(chunks)

        with cache_lock:
            cache[first_line] = (now, full_response)

        client_sock.sendall(full_response)
    finally:
        client_sock.close()


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as proxy:
        proxy.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        proxy.bind((PROXY_HOST, PROXY_PORT))
        proxy.listen(5)
        print(f"Caching proxy listening on {PROXY_HOST}:{PROXY_PORT} -> {TARGET_HOST}:{TARGET_PORT}")
        while True:
            conn, _ = proxy.accept()
            threading.Thread(target=handle_proxy, args=(conn,), daemon=True).start()


if __name__ == "__main__":
    main()

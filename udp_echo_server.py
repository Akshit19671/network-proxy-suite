import socket

HOST = "127.0.0.1"
PORT = 9090


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server:
        server.bind((HOST, PORT))
        print(f"UDP Echo server listening on {HOST}:{PORT}")
        while True:
            data, addr = server.recvfrom(4096)
            print(f"[UDP] {addr} -> {data.decode('utf-8', errors='ignore')}")
            server.sendto(data, addr)


if __name__ == "__main__":
    main()

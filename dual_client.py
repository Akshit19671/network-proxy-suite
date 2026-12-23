import argparse
import socket


def run_tcp(host: str, port: int) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        s.sendall(b"GET / HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n")
        print(s.recv(4096).decode("utf-8", errors="ignore"))


def run_udp(host: str, port: int, message: str) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.sendto(message.encode("utf-8"), (host, port))
        data, _ = s.recvfrom(4096)
        print(f"UDP Echo: {data.decode('utf-8', errors='ignore')}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Dual-mode TCP/UDP network client")
    parser.add_argument("--mode", choices=["tcp", "udp"], required=True)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, required=True)
    parser.add_argument("--msg", default="Hello Network Suite")
    args = parser.parse_args()

    if args.mode == "tcp":
        run_tcp(args.host, args.port)
    else:
        run_udp(args.host, args.port, args.msg)

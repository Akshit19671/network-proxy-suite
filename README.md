# Network Server & Proxy Suite

A Computer Networks capstone project implementing a **Python TCP/HTTP web server**, **UDP echo server**, **HTTP caching proxy server**, and **dual-mode TCP/UDP client** from raw sockets.

**Live Website:** [https://akshit19671.github.io/network-proxy-suite/](https://akshit19671.github.io/network-proxy-suite/)  
**Portfolio:** [https://akshit19671.github.io/portfolio/](https://akshit19671.github.io/portfolio/)  
**Repository:** [https://github.com/Akshit19671/network-proxy-suite](https://github.com/Akshit19671/network-proxy-suite)

## Components

- `tcp_http_server.py` — Multi-threaded TCP/HTTP server on port `8080`.
- `udp_echo_server.py` — UDP echo server on port `9090`.
- `caching_proxy.py` — Thread-safe HTTP caching proxy on port `8888` with TTL cache hits/misses.
- `dual_client.py` — CLI client supporting both `--mode tcp` and `--mode udp`.

## Technologies Used

- **Python 3** (`socket`, `threading`, `argparse`, `time`)
- **Protocols:** TCP/IP, HTTP/1.1, UDP, Proxy Caching

## How to Use

1. Clone the repository:
   ```bash
   git clone https://github.com/Akshit19671/network-proxy-suite.git
   cd network-proxy-suite
   ```
2. Start the TCP/HTTP server and caching proxy in separate terminals:
   ```bash
   python tcp_http_server.py
   python caching_proxy.py
   ```
3. Query via the dual-mode client:
   ```bash
   python dual_client.py --mode tcp --port 8888
   ```
4. Test the UDP echo server:
   ```bash
   python udp_echo_server.py
   python dual_client.py --mode udp --port 9090 --msg "Ping!"
   ```

## Author

**Akshit** — [GitHub](https://github.com/Akshit19671) | [LinkedIn](https://www.linkedin.com/in/akshit-ror-007969330)

# server.py
import http.server
import socketserver
import webbrowser
import threading
import os

HOST = "127.0.0.1"
PORT = 5500

os.chdir(os.path.dirname(os.path.abspath(__file__)))


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        super().end_headers()


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def start_server(host: str, port: int) -> Server:
    try:
        return Server((host, port), Handler)
    except OSError:
        return Server((host, 0), Handler)


target_file = "" if os.path.exists("index.html") else "codesys_2d_architecture_mapper_plcopen_xml.html"

with start_server(HOST, PORT) as server:
    actual_port = server.server_address[1]
    url = f"http://{HOST}:{actual_port}/{target_file}"
    print(f"Live Server: {url}")
    threading.Timer(0.8, lambda: webbrowser.open(url)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped")

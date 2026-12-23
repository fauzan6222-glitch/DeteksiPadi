"""Server demo lokal untuk folder docs. Dapat dijalankan tanpa menginstal pustaka ML."""
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import webbrowser

if __name__ == "__main__":
    folder=Path(__file__).resolve().parent/"docs"
    with ThreadingHTTPServer(("127.0.0.1",8000),partial(SimpleHTTPRequestHandler,directory=str(folder))) as server:
        print("Buka http://127.0.0.1:8000/  |  Tekan Ctrl+C untuk berhenti.",flush=True)
        webbrowser.open("http://127.0.0.1:8000/")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

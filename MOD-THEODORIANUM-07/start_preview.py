from pathlib import Path
import http.server,functools,webbrowser
root=Path(__file__).resolve().parent
handler=functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(root))
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),handler)
url=f"http://127.0.0.1:{server.server_port}/ansicht.html"
print(url);webbrowser.open(url)
try:server.serve_forever()
except KeyboardInterrupt:server.server_close()

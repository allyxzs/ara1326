"""Local-only HTTP server on 127.0.0.1:13260 (stdlib only)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import RouteError, demo, route
from .web import PAGINA
PORTA=13260
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def _send(self,code,ctype,body):
        data=body.encode("utf-8"); self.send_response(code)
        self.send_header("Content-Type",ctype); self.send_header("Content-Length",str(len(data))); self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path=="/": self._send(200,"text/html; charset=utf-8",PAGINA)
        elif self.path=="/api/health": self._send(200,"application/json",json.dumps({"ok":True,"agente":"ara1326","porta":PORTA}))
        elif self.path=="/api/demo": self._send(200,"application/json",json.dumps(demo(),ensure_ascii=False))
        else: self._send(404,"application/json",json.dumps({"error":"not found"}))
    def do_POST(self):
        if self.path!="/api/route": return self._send(404,"application/json",json.dumps({"error":"not found"}))
        try:
            length=int(self.headers.get("Content-Length") or 0)
            data=json.loads(self.rfile.read(length) or b"{}")
            self._send(200,"application/json",json.dumps(route(data),ensure_ascii=False))
        except (ValueError,RouteError) as exc:
            self._send(400,"application/json",json.dumps({"error":str(exc)}))
def serve(port=PORTA):
    print(f"ARA 1326 at http://127.0.0.1:{port}/")
    ThreadingHTTPServer(("127.0.0.1",port),Handler).serve_forever()

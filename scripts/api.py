from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse,parse_qs
from store import query,load
import json
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        u=urlparse(self.path); q=parse_qs(u.query)
        if u.path=='/api/updates/latest': result=load('latest_updates.json')
        elif u.path in ('/api/events','/api/events/upcoming'): result=query(q.get('ip',[None])[0],u.path.endswith('/upcoming'))
        else: self.send_error(404); return
        b=json.dumps(result,ensure_ascii=False).encode(); self.send_response(200); self.send_header('Content-Type','application/json; charset=utf-8'); self.end_headers(); self.wfile.write(b)
HTTPServer(('127.0.0.1',8765),Handler).serve_forever()

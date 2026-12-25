from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class Universe(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            prefix, amount = self.path.rsplit('/', 1)
            if prefix != '/addMoney':
                raise ValueError
            money = int(amount)
        except ValueError:
            self.send_error(400)
            return
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(money).encode())

if __name__ == '__main__':
    HTTPServer(('127.0.0.1', 8000), Universe).serve_forever()

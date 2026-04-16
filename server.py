import json
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler

TODOS_FILE = os.path.join(os.path.dirname(__file__), 'todos.json')


def read_todos():
    with open(TODOS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def write_todos(todos):
    with open(TODOS_FILE, 'w', encoding='utf-8') as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/api/todos':
            self._json_response(200, read_todos())
        else:
            super().do_GET()

    def do_POST(self):
        if self.path == '/api/todos':
            length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(length)
            todos = json.loads(body)
            write_todos(todos)
            self._json_response(200, {'ok': True})
        else:
            self.send_error(404)

    def _json_response(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', len(body))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        pass


if __name__ == '__main__':
    port = 8000
    print(f'http://localhost:{port}')
    HTTPServer(('', port), Handler).serve_forever()

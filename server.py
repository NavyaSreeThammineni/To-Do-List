from http.server import SimpleHTTPRequestHandler, HTTPServer
import json
import os

TASKS_FILE = 'tasks.json'

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f)

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/tasks':
            tasks = load_tasks()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(tasks).encode())
        else:
            super().do_GET()

    def do_POST(self):
        if self.path == '/add':
            length = int(self.headers.get('Content-Length'))
            data = json.loads(self.rfile.read(length))
            tasks = load_tasks()
            tasks.append(data)
            save_tasks(tasks)
            self.send_response(200)
            self.end_headers()

    def do_DELETE(self):
        if self.path.startswith('/delete/'):
            index = int(self.path.split('/')[-1])
            tasks = load_tasks()
            if 0 <= index < len(tasks):
                tasks.pop(index)
                save_tasks(tasks)
            self.send_response(200)
            self.end_headers()

    def do_PUT(self):
        if self.path.startswith('/toggle/'):
            index = int(self.path.split('/')[-1])
            tasks = load_tasks()
            if 0 <= index < len(tasks):
                tasks[index]['completed'] = not tasks[index]['completed']
                save_tasks(tasks)
            self.send_response(200)
            self.end_headers()

if __name__ == '__main__':
    server = HTTPServer(('localhost', 8000), Handler)
    print("Server started at http://localhost:8000")
    server.serve_forever()

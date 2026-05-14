import http.server
import socketserver
import os

PORT = 8000

class RequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"Salom, Dunyo!")

    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        body = self.rfile.read(content_length)
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(body)

def run_server():
    with socketserver.TCPServer(("", PORT), RequestHandler) as httpd:
        print("Server is running at port", PORT)
        httpd.serve_forever()

def main():
    run_server()

if __name__ == "__main__":
    main()

class StaticFileServer(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def do_GET(self):
        url_parts = self.path.split('/')
        if len(url_parts) > 1 and url_parts[1] == 'static':
            file_path = '.' + self.path
            if os.path.exists(file_path) and os.path.isfile(file_path):
                self.send_response(200)
                mime_type = self.get_mime_type(file_path)
                self.send_header("Content-type", mime_type)
                self.end_headers()
                with open(file_path, 'rb') as file:
                    self.wfile.write(file.read())
            else:
                self.send_response(404)
                self.send_header("Content-type", "text/plain")
                self.end_headers()
                self.wfile.write(b"File not found")
        else:
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(b"Salom, Dunyo!")

    def get_mime_type(self, file_path):
        if file_path.endswith('.html'):
            return 'text/html'
        elif file_path.endswith('.css'):
            return 'text/css'
        elif file_path.endswith('.js'):
            return 'application/javascript'
        elif file_path.endswith('.png'):
            return 'image/png'
        elif file_path.endswith('.jpg'):
            return 'image/jpeg'
        else:
            return 'application/octet-stream'

def run_static_server():
    with socketserver.TCPServer(("", PORT), StaticFileServer) as httpd:
        print("Server is running at port", PORT)
        httpd.serve_forever()

def run():
    run_static_server()

run()
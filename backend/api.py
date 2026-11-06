from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class AtlasAPI(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/":
            response = {
                "project": "PROJECT ATLAS",
                "status": "running",
                "version": "1.0"
            }

        elif self.path == "/health":
            response = {
                "status": "healthy"
            }

        else:
            response = {
                "error": "Route not found"
            }
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())
            return

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(response).encode())

def main():
    server = HTTPServer(("127.0.0.1", 8000), AtlasAPI)
    print("ATLAS API started on port 8000")
    server.serve_forever()

if __name__ == "__main__":
    main()
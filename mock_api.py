import http.server
import socketserver
import sys
import json

port = int(sys.argv[1])
service_name = sys.argv[2]

class MockAPIHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        response = {
            "versions": {
                "values": [
                    {
                        "id": "v3.0",
                        "status": "stable",
                        "service": service_name,
                        "mode": "Simulation / Mock API"
                    }
                ]
            }
        }
        self.wfile.write(json.dumps(response, indent=2).encode('utf-8'))

    def log_message(self, format, *args):
        pass

print(f"Starting mock {service_name} API on port {port}")
try:
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", port), MockAPIHandler) as httpd:
        httpd.serve_forever()
except Exception as e:
    print(f"Error starting server: {e}")

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

DATABASE_FILE = "db.json"

API_KEY = "abc123xyz"


def load_database():
    with open(DATABASE_FILE, "r") as file:
        return json.load(file)


def save_database(data):
    with open(DATABASE_FILE, "w") as file:
        json.dump(data, file, indent=4)


class SimpleAPI(BaseHTTPRequestHandler):

    def check_api_key(self):
        key = self.headers.get("X-API-Key")
        return key == API_KEY
    
    def send_json(self, status, data):
        response = json.dumps(data).encode()
        self.send_response(status)
        self.send_header(
        "Content-Type",
        "application/json"
        )
        self.send_header(
        "Content-Length",
        str(len(response))
        )
        self.end_headers()
        self.wfile.write(response)
    
    def do_GET(self):
        
        if self.path == "/info/":
            if not self.check_api_key():
                data = {
                        "success": False,
                        "error": "Unauthorized"
                        }
                self.send_json(401, data)
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            database = load_database()
            students = database["students"]
            data = {
                "success": True,
                "data": students
                }

            self.send_json(200, data)

        else:
            self.send_response(404)
            self.end_headers()


server = HTTPServer(("", 5000), SimpleAPI)

print("Server running on port 5000...")
server.serve_forever()

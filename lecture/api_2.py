from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from urllib.parse import urlparse, parse_qs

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
        
        
    def read_json_body(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length)
        return json.loads(body)

    
    def do_GET(self):
        
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        
        if parsed.path == "/info/":
            if not self.check_api_key():
                data = {
                        "success": False,
                        "error": "Unauthorized"
                        }
                self.send_json(401, data)
                return
            # self.send_response(200)
            # self.send_header("Content-Type", "text/html")
            # self.end_headers()
            database = load_database()
            students = database["students"]
            
            id = params.get("id", [None])[0]
            if id:
                students = [
                student
                for student in students
                if student["id"] == int(id)
                ]
                data = {
                    "success": True,
                    "data": students
                    }
    
                self.send_json(200, data)


            data = {
                "success": True,
                "data": students
                }

            self.send_json(200, data)

        else:
            self.send_response(404)
            self.end_headers()

    
    def do_POST(self):
        if self.path == "/info/":
            if not self.check_api_key():
                data = {
                        "success": False,
                        "error": "Unauthorized"
                        }
                self.send_json(401, data)
                return
            
            data = self.read_json_body()
            database = load_database()
            students = database["students"]
            
            student = {
                "id": data["id"],
                "name": data["name"],
                "department": data["department"],
                "semester": data["semester"],
                "cgpa": data["cgpa"]
                }

            students.append(student)
            save_database(database)

            data = {
                "success": True,
                "data": student
                }

            self.send_json(200, data)

        else:
            self.send_response(404)
            self.end_headers()

    
server = HTTPServer(("", 5000), SimpleAPI)

print("Server running on port 5000...")
server.serve_forever()

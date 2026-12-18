from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import json
import base64

DATABASE_FILE = "employee_db.json"
API_KEY = "abc123xyz"
USERNAME = "admin"
PASSWORD = "12345"


def load_database():
    with open(DATABASE_FILE, "r") as file:
        return json.load(file)


def save_database(data):
    with open(DATABASE_FILE, "w") as file:
        json.dump(data, file, indent=4)


class EmployeeAPI(BaseHTTPRequestHandler):
    

    # ---------- helpers ----------  #
    def send_json(self, status, data):
        response = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

    def read_json_body(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length)
        return json.loads(body)

   

    def check_api_key(self):
        return self.headers.get("X-API-Key") == API_KEY

    def check_basic_auth(self):
        auth_header = self.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Basic "):
            return False
        try:
            encoded = auth_header.split(" ", 1)[1]
            decoded = base64.b64decode(encoded).decode()
            username, password = decoded.split(":", 1)
        except Exception:
            return False
        return username == USERNAME and password == PASSWORD
    
     # B1. get all employees data
    def do_GET(self):
            parsed = urlparse(self.path)
            path = parsed.path.rstrip("/")
            params = parse_qs(parsed.query)
    
            database = load_database()
            employees = database["employees"]
    
            
            if path == "/api/employees": 
              
                self.send_json(200, {"success": True, "data": students})
                # print(department)
                return
    
    
    

   
  


server = HTTPServer(("", 5000), EmployeeAPI)
print("Employee API running on port 5000...")
server.serve_forever()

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
                # B2 : filter by dept and sort by salary
                department=params.get("department", [None])[0]
                salary_sort = params.get("salary_sort", [None])[0]
                min_salary = params.get("min_salary", [None])[0]
                
                if department:
                    employees = [e for e in employees if e["department"]==department]
                
                if salary_sort == "asc":
                    employees = sorted(employees, key=lambda x: x["salary"])
                elif salary_sort == "desc":
                    employees = sorted(employees, key=lambda x: x["salary"], reverse=True)
                    
                if min_salary:
                    employees = [e for e in employees if e["salary"] >= int(min_salary)]
                                    
                self.send_json(200, {"success": True, "data": employees})
                # print(department)
                return
            
            # B4 : Get employee by ID
            if path.startswith("/api/employees/"):
                try:
                    employee_id = int(path.split("/")[-1])

                    for employee in employees:
                        if employee["id"] == employee_id:
                            self.send_json(200, {
                                "success": True,
                                "data": employee
                            })
                            return

                    self.send_json(404, {
                        "success": False,
                        "error": "Employee not found"
                    })
                    return

                except ValueError:
                    self.send_json(400, {
                        "success": False,
                        "error": "Invalid employee ID"
                    })
                    return
                
        
    
    
    

   
  


server = HTTPServer(("", 5000), EmployeeAPI)
print("Employee API running on port 5000...")
server.serve_forever()

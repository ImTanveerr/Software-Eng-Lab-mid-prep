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
        parts = path.split("/")
        params = parse_qs(parsed.query)

        database = load_database()
        employees = database["employees"]

        if path == "/api/employees":

            department = params.get("department", [None])[0]
            min_salary = params.get("min_salary", [None])[0]
            salary_range = params.get("salary_range", [None])[0]
            experience = params.get("experience", [None])[0]
            search = params.get("search", [None])[0]
            salary_sort = params.get("salary_sort", [None])[0]

            if salary_sort:
                if salary_sort == "asc":
                    employees.sort(key=lambda x: x["salary"])
                elif salary_sort == "desc":
                    employees.sort(key=lambda x: x["salary"], reverse=True)
                else:
                    self.send_json(
                        400, {"success": False, "error": "Invalid salary_sort value"}
                    )
                    return

            if search:
                search_lower = search.lower()
                employees = [
                    emp
                    for emp in employees
                    if search_lower in emp["name"].lower()
                    or search_lower in emp["department"].lower()
                ]

            if department:
                employees = [
                    emp for emp in employees if emp["department"] == department
                ]

            if experience:
                experience = int(experience)
                if experience < 0:
                    self.send_json(
                        400,
                        {"success": False, "error": "Experience cannot be negative"},
                    )
                    return
                employees = [
                    emp for emp in employees if emp["experience"] >= experience
                ]

            # if experience:
            #     try:
            #         experience = int(experience)
            #         employees = [emp for emp in employees if emp["experience"] >= experience]
            #     except ValueError:
            #         self.send_json(400, {"success": False, "error": "Invalid experience value"})
            #         return

            if min_salary:
                employees = [e for e in employees if e["salary"] >= int(min_salary)]

            if salary_range:
                employee_range = salary_range.split("-")
                if len(employee_range) == 2:

                    try:
                        min_range = int(employee_range[0])
                        max_range = int(employee_range[1])
                        employees = [
                            e
                            for e in employees
                            if min_range <= e["salary"] <= max_range
                        ]
                    except ValueError:
                        self.send_json(
                            400, {"success": False, "error": "Invalid salary range"}
                        )
                        return

            if not employees:
                self.send_json(404, {"success": False, "error": "No employees found"})
                return

            total_employees = len(employees)

            self.send_json(
                200,
                {
                    "success": True,
                    "data": employees,
                    "total_employees": total_employees,
                },
            )
            return

        # get employee by id
        try:
            employee_id = int(parts[-1])
            employee = next(
                (emp for emp in employees if emp["id"] == employee_id), None
            )
            if not employee:
                self.send_json(404, {"success": False, "error": "Employee not found"})
                return
            self.send_json(200, {"success": True, "data": employee})
        except ValueError:
            self.send_json(400, {"success": False, "error": "Invalid employee ID"})
            return


server = HTTPServer(("", 5000), EmployeeAPI)
print("Employee API running on port 5000...")
server.serve_forever()

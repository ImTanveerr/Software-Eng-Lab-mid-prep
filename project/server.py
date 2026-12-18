from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import json
import base64

DATABASE_FILE = "student_db.json"
API_KEY = "abc123xyz"
USERNAME = "admin"
PASSWORD = "12345"


def load_database():
    with open(DATABASE_FILE, "r") as file:
        return json.load(file)


def save_database(data):
    with open(DATABASE_FILE, "w") as file:
        json.dump(data, file, indent=4)


class StudentAPI(BaseHTTPRequestHandler):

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

    def get_student_id(self):
        # "/api/students/2" -> ['', 'api', 'students', '2']
        path = urlparse(self.path).path.rstrip("/")
        parts = path.split("/")
        
        if len(parts) == 4 and parts[1] == "api" and parts[2] == "students":
            return int(parts[3])          # may raise ValueError
        return None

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

    # ---------- GET ----------
    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/")
        params = parse_qs(parsed.query)

        database = load_database()
        students = database["students"]
        total_students = len(students)

        # GET /api/students  (+ optional ?department= &semester=)
        if path == "/api/students": 
            department = params.get("department", [None])[0]
            semester = params.get("semester", [None])[0]

            if department:
                students = [s for s in students if s["department"] == department]
            if semester:
                students = [s for s in students if s["semester"] == int(semester)]

            self.send_json(200, {"success": True, "data": students})
            # print(department)
            return

        # GET /api/students/<id>
        try:
            student_id = self.get_student_id()
        except ValueError:
            self.send_json(400, {"success": False, "error": "Invalid student ID"})
            return

        if student_id is not None:
            for student in students:
                if student["id"] == student_id:
                    self.send_json(200, {"success": True, "data": student, "total_students": total_students})
                    return
            self.send_json(404, {"success": False, "error": "Student not found"})
            return

        self.send_json(404, {"success": False, "error": "Endpoint not found"})

    # ---------- POST ----------
    def do_POST(self):
        if not self.check_api_key():
            self.send_json(401, {"success": False, "error": "Unauthorized"})
            return

        if urlparse(self.path).path.rstrip("/") != "/api/students":
            self.send_json(404, {"success": False, "error": "Endpoint not found"})
            return

        try:
            data = self.read_json_body()
        except Exception:
            self.send_json(400, {"success": False, "error": "Invalid JSON"})
            return

        for field in ("name", "department", "semester", "cgpa"):
            if field not in data:
                self.send_json(400, {"success": False, "error": f"{field} is required"})
                return

        database = load_database()
        students = database["students"]
        new_id = max(s["id"] for s in students) + 1 if students else 1

        student = {
            "id": new_id,
            "name": data["name"],
            "department": data["department"],
            "semester": data["semester"],
            "cgpa": data["cgpa"],
        }
        students.append(student)
        save_database(database)

        self.send_json(201, {
            "success": True,
            "message": "Student created successfully",
            "data": student,
        })

    # ---------- PUT (replace all fields) ----------
    def do_PUT(self):
        if not self.check_api_key():
            self.send_json(401, {"success": False, "error": "Unauthorized"})
            return
        try:
            student_id = self.get_student_id()
            if student_id is None:
                self.send_json(404, {"success": False, "error": "Endpoint not found"})
                return
            data = self.read_json_body()
            database = load_database()
            for student in database["students"]:
                if student["id"] == student_id:
                    student["name"] = data["name"]
                    student["department"] = data["department"]
                    student["semester"] = data["semester"]
                    student["cgpa"] = data["cgpa"]
                    save_database(database)
                    self.send_json(200, {
                        "success": True,
                        "message": "Student updated successfully",
                        "data": student,
                    })
                    return
            self.send_json(404, {"success": False, "error": "Student not found"})
        except Exception as e:
            self.send_json(400, {"success": False, "error": str(e)})

    # ---------- PATCH (update only sent fields) ----------
    def do_PATCH(self):
        if not self.check_api_key():
            self.send_json(401, {"success": False, "error": "Unauthorized"})
            return
        try:
            student_id = self.get_student_id()
            if student_id is None:
                self.send_json(404, {"success": False, "error": "Endpoint not found"})
                return
            data = self.read_json_body()
            database = load_database()
            for student in database["students"]:
                if student["id"] == student_id:
                    for key in ("name", "department", "semester", "cgpa"):
                        if key in data:
                            student[key] = data[key]
                    save_database(database)
                    self.send_json(200, {
                        "success": True,
                        "message": "Student partially updated",
                        "data": student,
                    })
                    return
            self.send_json(404, {"success": False, "error": "Student not found"})
        except Exception as e:
            self.send_json(400, {"success": False, "error": str(e)})

    # ---------- DELETE ----------
    def do_DELETE(self):
        if not self.check_api_key():
            self.send_json(401, {"success": False, "error": "Unauthorized"})
            return
        try:
            student_id = self.get_student_id()
            if student_id is None:
                self.send_json(404, {"success": False, "error": "Endpoint not found"})
                return
            database = load_database()
            students = database["students"]
            for student in students:
                if student["id"] == student_id:
                    students.remove(student)
                    save_database(database)
                    self.send_json(200, {
                        "success": True,
                        "message": "Student deleted successfully",
                    })
                    return
            self.send_json(404, {"success": False, "error": "Student not found"})
        except Exception as e:
            self.send_json(400, {"success": False, "error": str(e)})


server = HTTPServer(("", 5000), StudentAPI)
print("Student API running on port 5000...")
server.serve_forever()

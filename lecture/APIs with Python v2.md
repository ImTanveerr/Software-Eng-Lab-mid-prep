

| UNITED INTERNATIONAL UNIVERSITY Department of Computer Science and Engineering (CSE) CSE 3422: Software Engineering Laboratory Lab Manual  |  |  |
| :---: | ----- | ----- |

**Introduction to APIs with Python http.server**

*JSON File Database • Query Parameters • JSON Request Body • CRUD • Authentication*

# **1\. Introduction to APIs**

API stands for Application Programming Interface. An API provides a way for two software applications to communicate with each other.

Client Server  
 \| \|  
 \| \------ HTTP Request \-------\> \|  
 \| \|  
 \| \<----- HTTP Response \------- \|  
 \| \|

For example, a mobile application can request GET /api/students/1 and receive a JSON response containing a student's information.

# **2\. HTTP Requests and Responses**

An HTTP request normally contains a method, URL, headers, and sometimes a request body.

GET /api/students  
 Host: 127.0.0.1:5000

 POST /api/students  
 Content-Type: application/json

 {  
 "name": "Sakib",  
 "department": "CSE"  
 }

Common HTTP methods:

* 	  
  GET — retrieve data  
* 	  
  POST — create/send data  
* 	  
  PUT — update a resource  
* 	  
  PATCH — partially update a 	resource  
* 	  
  DELETE — delete a resource

Important HTTP status codes: 200 OK, 201 Created, 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, and 500 Internal Server Error.

# **3\. Python Built-in HTTP Server**

Python provides the http.server module, allowing us to build a basic HTTP server without installing external packages. BaseHTTPRequestHandler handles HTTP methods such as do\_GET(), do\_POST(), do\_PUT(), and do\_DELETE(). HTTPServer creates the server and listens for requests.

from http.server import BaseHTTPRequestHandler, HTTPServer

 class SimpleAPI(BaseHTTPRequestHandler):

 def do\_GET(self):  
 if self.path \== "/":  
 self.send\_response(200)  
 self.send\_header("Content-Type", "text/html")  
 self.end\_headers()  
 self.wfile.write(b"Hello, API World\!")

 else:  
 self.send\_response(404)  
 self.end\_headers()

 server \= HTTPServer(("", 5000), SimpleAPI)

 print("Server running on port 5000...")  
 server.serve\_forever()

Run the program with python server.py and open http\://127.0.0.1:5000/ in a browser.

# **4\. Project Structure**

project/  
 ├── server.py  
 └── database.json

The database.json file will act as a simple file-based database for this learning exercise.

# **5\. JSON Database**

{  
 "students": \[  
 {  
 "id": 1,  
 "name": "Rahim",  
 "department": "CSE",  
 "semester": 5,  
 "cgpa": 3.75  
 },  
 {  
 "id": 2,  
 "name": "Karim",  
 "department": "EEE",  
 "semester": 7,  
 "cgpa": 3.50  
 },  
 {  
 "id": 3,  
 "name": "Hasan",  
 "department": "CSE",  
 "semester": 6,  
 "cgpa": 3.90  
 }  
 \]  
 }

# **6\. Reading and Writing the JSON Database**

import json

 DATABASE\_FILE \= "database.json"

 def load\_database():  
 with open(DATABASE\_FILE, "r") as file:  
 return json.load(file)

 def save\_database(data):  
 with open(DATABASE\_FILE, "w") as file:  
 json.dump(data, file, indent=4)

load\_database() reads the JSON file into a Python dictionary. save\_database() writes the modified dictionary back to the JSON file.

# **7\. GET All Students**

Endpoint: GET /api/students

database \= load\_database()  
 students \= database\["students"\]

 self.send\_json(  
 200,  
 {  
 "success": True,  
 "data": students  
 }  
 )

{  
 "success": true,  
 "data": \[  
 {  
 "id": 1,  
 "name": "Rahim",  
 "department": "CSE",  
 "semester": 5,  
 "cgpa": 3.75  
 }  
 \]  
 }

# **8\. Query Parameters**

Query parameters are values passed through the URL and are useful for filtering or searching data.

GET /api/students?department=CSE

 GET /api/students?semester=6

 GET /api/students?department=CSE\&semester=6

from urllib.parse import urlparse, parse\_qs

 parsed \= urlparse(self.path)  
 params \= parse\_qs(parsed.query)

 department \= params.get("department", \[None\])\[0\]  
 semester \= params.get("semester", \[None\])\[0\]

For /api/students?department=CSE, the value of department becomes CSE.

if department:  
 students \= \[  
 student  
 for student in students  
 if student\["department"\] \== department  
 \]

 if semester:  
 students \= \[  
 student  
 for student in students  
 if student\["semester"\] \== int(semester)  
 \]

# **9\. GET One Student Using a Path Parameter**

Endpoint: GET /api/students/2

parts \= self.path.split("/")

 student\_id \= int(parts\[3\])

 for student in students:  
 if student\["id"\] \== student\_id:  
 self.send\_json(  
 200,  
 {  
 "success": True,  
 "data": student  
 }  
 )  
 return

The path parameter identifies a specific resource. In /api/students/2, the student ID is 2\.

# **10\. POST with a JSON Request Body**

POST is used to send data to the server, commonly to create a new record.

POST /api/students  
 Content-Type: application/json

 {  
 "name": "Sakib",  
 "department": "CSE",  
 "semester": 4,  
 "cgpa": 3.60  
 }

def read\_json\_body(self):  
 content\_length \= int(  
 self.headers.get("Content-Length", 0\)  
 )

 body \= self.rfile.read(content\_length)

 return json.loads(body)

After parsing the body, the values can be accessed using data\['name'\], data\['department'\], data\['semester'\], and data\['cgpa'\].

# **11\. Creating a New Student**

database \= load\_database()  
 students \= database\["students"\]

 new\_id \= (  
 max(student\["id"\] for student in students) \+ 1  
 if students  
 else 1  
 )

 student \= {  
 "id": new\_id,  
 "name": data\["name"\],  
 "department": data\["department"\],  
 "semester": data\["semester"\],  
 "cgpa": data\["cgpa"\]  
 }

 students.append(student)  
 save\_database(database)

{  
 "success": true,  
 "message": "Student created successfully",  
 "data": {  
 "id": 4,  
 "name": "Sakib",  
 "department": "CSE",  
 "semester": 4,  
 "cgpa": 3.60  
 }  
 }

# **12\. PUT Using Path Parameter and JSON Body**

PUT can update an existing record. The URL identifies which student should be updated, while the JSON body provides the new values.

PUT /api/students/4

 {  
 "name": "Sakib Ahmed",  
 "department": "CSE",  
 "semester": 5,  
 "cgpa": 3.80  
 }

The server extracts ID 4 from the URL, finds that record in database.json, updates its fields, saves the file, and returns the updated student.

# **13\. DELETE Using a Path Parameter**

DELETE /api/students/4

{  
 "success": true,  
 "message": "Student deleted successfully"  
 }

The server finds the student with ID 4, removes it from the list, saves database.json, and returns a success response.

# **14\. Sending JSON Responses**

def send\_json(self, status, data):

 response \= json.dumps(data).encode()

 self.send\_response(status)

 self.send\_header(  
 "Content-Type",  
 "application/json"  
 )

 self.send\_header(  
 "Content-Length",  
 str(len(response))  
 )

 self.end\_headers()

 self.wfile.write(response)

# **15\. Complete CRUD API**

The following implementation combines the concepts into one basic API. It uses database.json as storage and supports GET, query parameters, POST, PUT, and DELETE.

from http.server import BaseHTTPRequestHandler, HTTPServer  
 from urllib.parse import urlparse, parse\_qs  
 import json

 DATABASE\_FILE \= "database.json"

 def load\_database():  
 with open(DATABASE\_FILE, "r") as file:  
 return json.load(file)

 def save\_database(data):  
 with open(DATABASE\_FILE, "w") as file:  
 json.dump(data, file, indent=4)

 class StudentAPI(BaseHTTPRequestHandler):

 def send\_json(self, status, data):  
 response \= json.dumps(data).encode()

 self.send\_response(status)  
 self.send\_header("Content-Type", "application/json")  
 self.send\_header("Content-Length", str(len(response)))  
 self.end\_headers()

 self.wfile.write(response)

 def read\_json\_body(self):  
 content\_length \= int(  
 self.headers.get("Content-Length", 0\)  
 )

 body \= self.rfile.read(content\_length)  
 return json.loads(body)

 def do\_GET(self):  
 parsed \= urlparse(self.path)  
 path \= parsed.path  
 params \= parse\_qs(parsed.query)

 database \= load\_database()  
 students \= database\["students"\]

 if path \== "/api/students":

 department \= params.get(  
 "department", \[None\]  
 )\[0\]

 semester \= params.get(  
 "semester", \[None\]  
 )\[0\]

 if department:  
 students \= \[  
 student for student in students  
 if student\["department"\] \== department  
 \]

 if semester:  
 students \= \[  
 student for student in students  
 if student\["semester"\] \== int(semester)  
 \]

 self.send\_json(  
 200,  
 {  
 "success": True,  
 "data": students  
 }  
 )  
 return

 parts \= path.split("/")

 if (  
 len(parts) \== 4  
 and parts\[1\] \== "api"  
 and parts\[2\] \== "students"  
 ):  
 try:  
 student\_id \= int(parts\[3\])  
 except ValueError:  
 self.send\_json(  
 400,  
 {  
 "success": False,  
 "error": "Invalid student ID"  
 }  
 )  
 return

 for student in students:  
 if student\["id"\] \== student\_id:  
 self.send\_json(  
 200,  
 {  
 "success": True,  
 "data": student  
 }  
 )  
 return

 self.send\_json(  
 404,  
 {  
 "success": False,  
 "error": "Student not found"  
 }  
 )  
 return

 self.send\_json(  
 404,  
 {  
 "success": False,  
 "error": "Endpoint not found"  
 }  
 )

 def do\_POST(self):  
 if self.path \!= "/api/students":  
 self.send\_json(  
 404,  
 {  
 "success": False,  
 "error": "Endpoint not found"  
 }  
 )  
 return

 try:  
 data \= self.read\_json\_body()  
 database \= load\_database()  
 students \= database\["students"\]

 new\_id \= (  
 max(student\["id"\] for student in students) \+ 1  
 if students else 1  
 )

 student \= {  
 "id": new\_id,  
 "name": data\["name"\],  
 "department": data\["department"\],  
 "semester": data\["semester"\],  
 "cgpa": data\["cgpa"\]  
 }

 students.append(student)  
 save\_database(database)

 self.send\_json(  
 201,  
 {  
 "success": True,  
 "message": "Student created successfully",  
 "data": student  
 }  
 )

 except Exception as e:  
 self.send\_json(  
 400,  
 {  
 "success": False,  
 "error": str(e)  
 }  
 )

 def do\_PUT(self):  
 parts \= self.path.split("/")

 if len(parts) \!= 4:  
 self.send\_json(  
 404,  
 {  
 "success": False,  
 "error": "Invalid endpoint"  
 }  
 )  
 return

 try:  
 student\_id \= int(parts\[3\])  
 data \= self.read\_json\_body()

 database \= load\_database()  
 students \= database\["students"\]

 for student in students:  
 if student\["id"\] \== student\_id:

 student\["name"\] \= data\["name"\]  
 student\["department"\] \= data\["department"\]  
 student\["semester"\] \= data\["semester"\]  
 student\["cgpa"\] \= data\["cgpa"\]

 save\_database(database)

 self.send\_json(  
 200,  
 {  
 "success": True,  
 "message": "Student updated successfully",  
 "data": student  
 }  
 )  
 return

 self.send\_json(  
 404,  
 {  
 "success": False,  
 "error": "Student not found"  
 }  
 )

 except Exception as e:  
 self.send\_json(  
 400,  
 {  
 "success": False,  
 "error": str(e)  
 }  
 )

 def do\_DELETE(self):  
 parts \= self.path.split("/")

 if len(parts) \!= 4:  
 self.send\_json(  
 404,  
 {  
 "success": False,  
 "error": "Invalid endpoint"  
 }  
 )  
 return

 try:  
 student\_id \= int(parts\[3\])

 database \= load\_database()  
 students \= database\["students"\]

 for student in students:  
 if student\["id"\] \== student\_id:

 students.remove(student)  
 save\_database(database)

 self.send\_json(  
 200,  
 {  
 "success": True,  
 "message": "Student deleted successfully"  
 }  
 )  
 return

 self.send\_json(  
 404,  
 {  
 "success": False,  
 "error": "Student not found"  
 }  
 )

 except Exception as e:  
 self.send\_json(  
 400,  
 {  
 "success": False,  
 "error": str(e)  
 }  
 )

 server \= HTTPServer(  
 ("", 5000),  
 StudentAPI  
 )

 print("Student API running on port 5000...")  
 server.serve\_forever()

# **16\. Testing the API with cURL**

\# Get all students  
 curl http\://127.0.0.1:5000/api/students

 \# Filter by department  
 curl "http\://127.0.0.1:5000/api/students?department=CSE"

 \# Filter by semester  
 curl "http\://127.0.0.1:5000/api/students?semester=6"

 \# Filter by department and semester  
 curl "http\://127.0.0.1:5000/api/students?department=CSE\&semester=6"

 \# Get one student  
 curl http\://127.0.0.1:5000/api/students/2

 \# Create a student  
 curl \-X POST \-H "Content-Type: application/json" \-d '{"name":"Sakib","department":"CSE","semester":4,"cgpa":3.60}' http\://127.0.0.1:5000/api/students

 \# Update a student  
 curl \-X PUT \-H "Content-Type: application/json" \-d '{"name":"Sakib Ahmed","department":"CSE","semester":5,"cgpa":3.80}' http\://127.0.0.1:5000/api/students/4

 \# Delete a student  
 curl \-X DELETE http\://127.0.0.1:5000/api/students/4

# **17\. Basic Authentication**

Basic Authentication sends a username and password in the Authorization header. The credentials represent username:password encoded with Base64. Base64 is encoding, not encryption, so HTTPS should be used for real applications.

import base64

 USERNAME \= "admin"  
 PASSWORD \= "12345"

 def check\_basic\_auth(self):

 auth\_header \= self.headers.get("Authorization")

 if not auth\_header:  
 return False

 if not auth\_header.startswith("Basic "):  
 return False

 encoded \= auth\_header.split(" ", 1)\[1\]

 decoded \= base64.b64decode(encoded).decode()

 username, password \= decoded.split(":", 1\)

 return (  
 username \== USERNAME  
 and password \== PASSWORD  
 )

def do\_GET(self):

 if not self.check\_basic\_auth():  
 self.send\_response(401)  
 self.send\_header(  
 "WWW-Authenticate",  
 'Basic realm="API"'  
 )  
 self.end\_headers()  
 return

 \# Protected API logic

curl \-u admin:12345 http\://127.0.0.1:5000/api/students

# **18\. API Key Authentication**

An API key is a shared secret sent in an HTTP header. A simple classroom implementation can use X-API-Key.

API\_KEY \= "abc123xyz"

 def check\_api\_key(self):

 key \= self.headers.get("X-API-Key")

 return key \== API\_KEY

def do\_GET(self):

 if not self.check\_api\_key():  
 self.send\_json(  
 401,  
 {  
 "success": False,  
 "error": "Unauthorized"  
 }  
 )  
 return

 \# Protected API logic

curl \-H "X-API-Key: abc123xyz" http\://127.0.0.1:5000/api/students

For production systems, API keys should not be hard-coded in source code. Use secure configuration or environment variables, use HTTPS, and consider key rotation and access control.

# **19\. Path Parameters vs Query Parameters vs JSON Body**

HTTP REQUEST  
 \|  
 \+-----------+-----------+  
 \| \| \|  
 v v v  
 PATH QUERY JSON BODY  
 /students/2 ?department=CSE {  
 "name": "Sakib",  
 "cgpa": 3.60  
 }  
 \| \| \|  
 \+-----------+-----------+  
 \|  
 v  
 Python API  
 \|  
 v  
 database.json  
 \|  
 v  
 JSON Response

* 	  
  Path parameter: identifies a 	specific resource, e.g. /api/students/2  
* 	  
  Query parameter: filters or 	searches resources, e.g. /api/students?department=CSE  
* 	  
  JSON body: sends data for 	creation or update, e.g. POST or PUT.  
* 	  
  JSON database: stores the 	application's data for this exercise.  
* 	  
  JSON response: returns the 	result to the client.

# **20\. Error Handling**

A useful API should return meaningful status codes and JSON error messages.

{  
 "success": false,  
 "error": "Student not found"  
 }

For example, return 400 for invalid input, 401 for failed authentication, 404 when a student or endpoint does not exist, and 500 when an unexpected server-side error occurs.

# **21\. Learning Flow**

HTTP Basics  
 ↓  
 GET Request  
 ↓  
 Python HTTP Server  
 ↓  
 JSON Response  
 ↓  
 POST \+ JSON Request Body  
 ↓  
 Query Parameters  
 ↓  
 Path Parameters  
 ↓  
 JSON File Database  
 ↓  
 CRUD Operations  
 ↓  
 Status Codes \+ Error Handling  
 ↓  
 Basic Authentication  
 ↓  
 API Key Authentication  
 ↓  
 Postman / cURL Testing  
 ↓  
 SQLite / MySQL  
 ↓  
 Flask / FastAPI / Django REST Framework

# **22\. Learning Outcomes**

* 	  
  Explain what an API is and how 	client-server communication works.  
* 	  
  Understand HTTP methods, 	headers, status codes, and JSON.  
* 	  
  Create a basic API using 	Python's built-in http.server module.  
* 	  
  Read query parameters and path 	parameters.  
* 	  
  Read JSON data from a POST or 	PUT request body.  
* 	  
  Use a JSON file as a simple 	data store.  
* 	  
  Implement basic Create, Read, 	Update, and Delete operations.  
* 	  
  Return meaningful JSON 	responses and HTTP status codes.  
* 	  
  Understand Basic Authentication 	and API Key authentication.  
* 	  
  Test APIs using a browser, 	Postman, and cURL.

# **23\. Important Note**

Using a JSON file as a database is suitable for learning and small demonstrations. It is not a replacement for a real database in production. File locking, concurrent requests, transactions, indexing, scalability, security, and data integrity become important as an application grows. The natural next step is to replace database.json with SQLite and later a database such as MySQL or PostgreSQL.


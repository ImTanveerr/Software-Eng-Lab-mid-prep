

| UNITED INTERNATIONAL UNIVERSITY Department of Computer Science and Engineering (CSE) CSE 3422: Software Engineering Laboratory Lab Manual  |  |  |
| :---: | ----- | ----- |

	 	  
	 	

**Introduction to REST APIs with Python**

*Concepts, HTTP, Postman, Python Requests, CRUD and Building a Simple API*

# **Learning Objectives**

* 	  
  Explain what an API is and why 	APIs are used.  
* 	  
  Understand REST architecture 	and HTTP methods.  
* 	  
  Work with API endpoints, 	parameters, request bodies, and headers.  
* 	  
  Send API requests using 	Postman.  
* 	  
  Consume APIs using Python.  
* 	  
  Create a simple REST API using 	Python.  
* 	  
  Understand JSON request and 	response formats.  
* 	  
  Handle HTTP status codes and 	API errors.  
* 	  
  Perform basic CRUD operations.  
* 	  
  Understand authentication, 	pagination, and rate limiting.

# **1\. Introduction to APIs**

## **What is an API?**

API stands for Application Programming Interface. An API provides a defined way for one software application to communicate with another software application.

Mobile App  
 \|  
 \| HTTP Request  
 v  
 API  
 \|  
 \| Process Request  
 v  
 Database  
 \|  
 \| Data  
 v  
 API  
 \|  
 \| HTTP Response  
 v  
 Mobile App

## **Restaurant Analogy**

An API can be compared to a restaurant:

| 			Restaurant 		 | 			API 		 |
| :---- | :---- |
| 			Customer 		 | 			Client application 		 |
| 			Menu 		 | 			API documentation 		 |
| 			Order 		 | 			HTTP request 		 |
| 			Waiter 		 | 			API 		 |
| 			Kitchen 		 | 			Server 		 |
| 			Food 		 | 			Response 		 |
| 			Order confirmation 		 | 			Response information 		 |

# **2\. Types of APIs**

## **REST**

REST (Representational State Transfer) is an architectural style commonly used for web APIs. REST APIs commonly use HTTP, URLs/endpoints, JSON, HTTP methods, and HTTP status codes.

GET /api/products

## **SOAP**

SOAP (Simple Object Access Protocol) commonly uses XML and follows a more strict messaging structure.

## **GraphQL**

GraphQL allows clients to request exactly the data they need.

query {  
 user {  
 name  
 email  
 }  
 }

For this course, the primary focus is REST APIs.

# **3\. Understanding RESTful APIs**

REST APIs expose resources through URLs. Typical resources in an online shopping system include users, products, orders, payments, and categories.

/api/users  
 /api/products  
 /api/orders  
 /api/payments  
 /api/categories

# **4\. HTTP Methods**

## **GET**

Used to retrieve information.

GET /api/products

\[  
 {  
 "id": 1,  
 "name": "Laptop",  
 "price": 75000  
 },  
 {  
 "id": 2,  
 "name": "Mouse",  
 "price": 1500  
 }  
 \]

## **POST**

Normally used to create a new resource.

POST /api/products

{  
 "name": "Keyboard",  
 "price": 2500  
 }

## **PUT**

Generally used to replace or update an existing resource.

PUT /api/products/3

{  
 "name": "Mechanical Keyboard",  
 "price": 5000  
 }

## **PATCH**

Generally used for a partial update.

PATCH /api/products/3

{  
 "price": 4500  
 }

## **DELETE**

Used to remove a resource.

DELETE /api/products/3

{  
 "message": "Product deleted successfully"  
 }

# **5\. CRUD Operations**

CRUD means Create, Read, Update, and Delete.

| 			Operation 		 | 			HTTP Method 		 | 			Example 		 |
| :---- | :---- | :---- |
| 			Create 		 | 			POST 		 | 			/api/products 		 |
| 			Read 		 | 			GET 		 | 			/api/products 		 |
| 			Update 		 | 			PUT/PATCH 		 | 			/api/products/5 		 |
| 			Delete 		 | 			DELETE 		 | 			/api/products/5 		 |

# **6\. API Endpoints and URLs**

An endpoint identifies a specific API resource or operation.

https\://example.com/api/products

 https\://example.com \-\> Base URL  
 /api/products \-\> Endpoint/path  
 /api/products/10 \-\> Specific product resource

# **7\. Path Parameters**

Path parameters identify a specific resource.

GET /api/products/10  
 GET /api/users/25

# **8\. Query Parameters**

Query parameters are commonly used for filtering, searching, sorting, and pagination.

GET /api/products?category=electronics

 GET /api/products?min\_price=1000\&max\_price=5000

 GET /api/products?category=electronics\&page=2\&limit=10

# **9\. Request Body**

POST, PUT, and PATCH requests often contain data in the request body.

POST /api/users  
 Content-Type: application/json

 {  
 "name": "Rahim",  
 "email": "rahim@example.com",  
 "age": 25  
 }

# **10\. HTTP Headers**

Headers provide additional information about a request or response.

Content-Type: application/json  
 Authorization: Bearer abc123xyz  
 Accept: application/json  
 User-Agent: MyApplication/1.0

# **11\. HTTP Status Codes**

The server returns a status code with the response.

| 			Status 		 | 			Meaning 		 |
| :---- | :---- |
| 			200 OK 		 | 			Request successful 		 |
| 			201 Created 		 | 			New resource successfully created 		 |
| 			400 Bad Request 		 | 			Invalid client request 		 |
| 			401 Unauthorized 		 | 			Authentication required or invalid 		 |
| 			403 Forbidden 		 | 			Authenticated but not permitted 		 |
| 			404 Not Found 		 | 			Resource does not exist 		 |
| 			429 Too Many Requests 		 | 			Rate limit exceeded 		 |
| 			500 Internal Server Error 		 | 			Server-side error 		 |

A useful general classification is:

2xx \-\> Success  
 3xx \-\> Redirection  
 4xx \-\> Client error  
 5xx \-\> Server error

# **12\. JSON**

JSON (JavaScript Object Notation) is a common data format for REST APIs.

{  
 "id": 101,  
 "name": "Saif",  
 "email": "saif@example.com",  
 "active": true  
 }

JSON can also contain arrays and nested objects:

{  
 "students": \[  
 {  
 "id": 1,  
 "name": "Rahim"  
 },  
 {  
 "id": 2,  
 "name": "Karim"  
 }  
 \]  
 }

# **13\. Hands-on with Postman**

Postman can be used to test APIs without writing client-side code.

## **GET Request**

GET https\://jsonplaceholder.typicode.com/posts

## **Specific Resource**

GET https\://jsonplaceholder.typicode.com/posts/1

{  
 "userId": 1,  
 "id": 1,  
 "title": "Sample title",  
 "body": "Sample post body"  
 }

## **POST Request**

In Postman select Body \-\> raw \-\> JSON and send:

POST https\://jsonplaceholder.typicode.com/posts

 {  
 "title": "My First API Request",  
 "body": "Learning REST API",  
 "userId": 1  
 }

# **14\. Calling APIs Using Python**

The requests library is one of the most popular ways to consume HTTP APIs in Python.

pip install requests

## **GET Request**

import requests

 url \= "https\://jsonplaceholder.typicode.com/posts"

 response \= requests.get(url)

 print(response.status\_code)

 if response.status\_code \== 200:  
 data \= response.json()

 for post in data\[:5\]:  
 print(post\["id"\], post\["title"\])  
 else:  
 print("Request failed")

# **15\. Handling API Errors in Python**

import requests

 url \= "https\://jsonplaceholder.typicode.com/posts"

 try:  
 response \= requests.get(url, timeout=10)

 if response.status\_code \== 200:  
 data \= response.json()  
 print(data\[:5\])

 elif response.status\_code \== 404:  
 print("Resource not found")

 else:  
 print("Request failed:", response.status\_code)

 except requests.exceptions.Timeout:  
 print("Request timed out")

 except requests.exceptions.RequestException as e:  
 print("API error:", e)

# **16\. Sending Query Parameters Using Python**

import requests

 url \= "https\://example.com/products"

 params \= {  
 "category": "book",  
 "page": 2  
 }

 response \= requests.get(url, params=params)

 print(response.url)  
 print(response.json())

The requests library builds the query string automatically.

# **17\. Sending JSON Body Using Python**

import requests

 url \= "https\://jsonplaceholder.typicode.com/posts"

 payload \= {  
 "title": "Learning APIs",  
 "body": "This is my first POST request",  
 "userId": 1  
 }

 response \= requests.post(url, json=payload)

 print(response.status\_code)  
 print(response.json())

# **18\. Sending Headers**

import requests

 url \= "https\://example.com/api/users"

 headers \= {  
 "Content-Type": "application/json",  
 "Accept": "application/json"  
 }

 response \= requests.get(  
 url,  
 headers=headers  
 )

 print(response.json())

# **19\. Authentication**

Many real-world APIs require authentication. A common approach is a bearer token.

Authorization: Bearer YOUR\_TOKEN

import requests

 url \= "https\://example.com/api/profile"

 headers \= {  
 "Authorization": "Bearer YOUR\_TOKEN"  
 }

 response \= requests.get(  
 url,  
 headers=headers  
 )

 print(response.json())

Common authentication approaches include API keys, bearer tokens, JWT, and OAuth 2.0. Never hard-code real API keys in publicly shared source code.

# **20\. JavaScript Example**

fetch("https\://jsonplaceholder.typicode.com/posts")  
 .then(response \=\> response.json())  
 .then(data \=\> {  
 console.log(data.slice(0, 5));  
 })  
 .catch(error \=\> {  
 console.error("API Error:", error);  
 });

## **Modern async/await version**

async function getPosts() {  
 try {  
 const response \= await fetch(  
 "https\://jsonplaceholder.typicode.com/posts"  
 );

 if (\!response.ok) {  
 throw new Error("Request failed");  
 }

 const data \= await response.json();

 console.log(data.slice(0, 5));

 } catch (error) {  
 console.error(error);  
 }  
 }

 getPosts();

# **21\. Practical Mini Project: Student Management API**

Students will create a REST API for managing students.

## **Student Object**

{  
 "id": 1,  
 "name": "Rahim",  
 "email": "rahim@example.com",  
 "department": "CSE",  
 "semester": 5  
 }

## **Required Endpoints**

GET /api/students  
 GET /api/students/{id}  
 POST /api/students  
 PUT /api/students/{id}  
 PATCH /api/students/{id}  
 DELETE /api/students/{id}

## **Filtering**

GET /api/students?department=CSE  
 GET /api/students?semester=5

## **Example POST**

POST /api/students

 {  
 "name": "Hasan",  
 "email": "hasan@example.com",  
 "department": "CSE",  
 "semester": 5  
 }

A successful response could be:

{  
 "id": 3,  
 "name": "Hasan",  
 "email": "hasan@example.com",  
 "department": "CSE",  
 "semester": 5  
 }

# **22\. Error Handling**

A good API should return meaningful errors.

400 Bad Request

 {  
 "error": "Name is required"  
 }

404 Not Found

 {  
 "error": "Student with ID 10 not found"  
 }

201 Created

 {  
 "message": "Student created successfully",  
 "data": {  
 "id": 3,  
 "name": "Hasan"  
 }  
 }

# **23\. Pagination**

When an API contains thousands or millions of records, returning everything at once is inefficient. APIs commonly use pagination.

GET /api/students?page=1\&limit=10

{  
 "page": 1,  
 "limit": 10,  
 "total": 125,  
 "data": \[  
 {  
 "id": 1,  
 "name": "Rahim"  
 }  
 \]  
 }

The next page can be requested with:

GET /api/students?page=2\&limit=10

# **24\. Rate Limiting**

APIs may limit how many requests a client can make. For example, an API might allow 100 requests per minute.

429 Too Many Requests

 {  
 "error": "Rate limit exceeded",  
 "retry\_after": 30  
 }

Rate limiting protects servers from excessive traffic and abuse.

# **25\. Authentication and Authorization**

Authentication answers: Who are you? Authorization answers: What are you allowed to do?

User logs in  
 ↓  
 Server verifies credentials  
 ↓  
 Server returns access token  
 ↓  
 Client sends token with future requests

Authorization: Bearer eyJhbGciOi...

For example, a normal user might be allowed to retrieve their profile, while an administrator may also be allowed to delete users.

Common authentication approaches include API keys, bearer tokens, JWT, and OAuth 2.0.

# **26\. Key Takeaways**

| 			Concept 		 | 			Meaning 		 |
| :---- | :---- |
| 			API 		 | 			Allows applications to communicate. 		 |
| 			REST 		 | 			Common architectural style for web APIs. 		 |
| 			GET 		 | 			Retrieve data. 		 |
| 			POST 		 | 			Create data. 		 |
| 			PUT/PATCH 		 | 			Update data. 		 |
| 			DELETE 		 | 			Delete data. 		 |
| 			JSON 		 | 			Common data format for REST APIs. 		 |
| 			Endpoint 		 | 			URL through which an API resource is accessed. 		 |
| 			Query Parameter 		 | 			Used for filtering, options, and pagination. 		 |
| 			Path Parameter 		 | 			Used to identify a specific resource. 		 |
| 			Request Body 		 | 			Data sent to the server. 		 |
| 			Status Code 		 | 			Indicates the result of a request. 		 |
| 			Postman 		 | 			Tool for testing APIs. 		 |
| 			Python requests 		 | 			Library for consuming APIs programmatically. 		 |

The complete API lifecycle:

Client  
 \|  
 \| HTTP Request  
 \| GET /api/students?page=1  
 v  
 REST API  
 \|  
 \| Validate request  
 \| Process business logic  
 v  
 Database / JSON DB  
 \|  
 \| Retrieve data  
 v  
 REST API  
 \|  
 \| HTTP Response  
 \| 200 OK  
 \| JSON  
 v  
 Client


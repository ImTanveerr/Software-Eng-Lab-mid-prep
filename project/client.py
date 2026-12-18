import requests

BASE = "http://127.0.0.1:5000/api/students"
HEADERS = {"X-API-Key": "abc123xyz"}

try:
    # READ all
    r = requests.get(BASE, timeout=5)
    print("GET all:", r.status_code, len(r.json()["data"]), "students")

    # READ with query params
    r = requests.get(BASE, params={"department": "CSE", "semester": 6}, timeout=5)
    print("GET filter:", r.url, r.json()["data"])

    # CREATE
    new = {"name": "Sakib", "department": "CSE", "semester": 4, "cgpa": 3.60}
    r = requests.post(BASE, json=new, headers=HEADERS, timeout=5)
    print("POST:", r.status_code, r.json())
    sid = r.json()["data"]["id"]

    # UPDATE (PUT = all fields)
    upd = {"name": "Sakib Ahmed", "department": "CSE", "semester": 5, "cgpa": 3.80}
    r = requests.put(f"{BASE}/{sid}", json=upd, headers=HEADERS, timeout=5)
    print("PUT:", r.status_code, r.json()["data"])

    # UPDATE (PATCH = some fields)
    r = requests.patch(f"{BASE}/{sid}", json={"cgpa": 3.95}, headers=HEADERS, timeout=5)
    print("PATCH:", r.status_code, r.json()["data"])

    # DELETE
    r = requests.delete(f"{BASE}/{sid}", headers=HEADERS, timeout=5)
    print("DELETE:", r.status_code, r.json())

    # Confirm it is gone
    r = requests.get(f"{BASE}/{sid}", timeout=5)
    print("GET deleted:", r.status_code, r.json())

    # Without API key -> 401
    r = requests.post(BASE, json=new, timeout=5)
    print("POST no key:", r.status_code, r.json())

except requests.exceptions.ConnectionError:
    print("Server is not running. Start it with: python server.py")
except requests.exceptions.RequestException as e:
    print("API error:", e)

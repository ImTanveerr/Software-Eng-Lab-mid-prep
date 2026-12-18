import requests

url = "https://jsonplaceholder.typicode.com/posts/9999"

try:
    response = requests.get(url, timeout=10)
    
    if response.status_code == 200:
        data = response.json()
        print(data[:5])
    
    elif response.status_code == 404:
        print("Resource not found")
    else:
        print("Request failed:", response.status_code)

except requests.exceptions.Timeout: print("Request timed out")

except requests.exceptions.RequestException as e:print("API error:", e)

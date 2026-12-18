import requests

url = "https://jsonplaceholder.typicode.com/posts"

headers = {
    "Accept": "application/json"
}

response = requests.get(url, headers=headers)

print("Status:", response.status_code)
print("Headers:", response.headers)
print("First post:", response.json()[0])
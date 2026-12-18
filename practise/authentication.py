import requests

url = "https://jsonplaceholder.typicode.com/posts"

headers = {
"Authorization": "Bearer_YOUR_TOKEN"
}

response = requests.get(
url,
headers=headers
)

print(response.json())
# print("Status:", response.status_code)
# print("Headers:", response.headers)
# print("First post:", response.json()[0])
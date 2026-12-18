import requests

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)

print(response.status_code)

if response.status_code == 200:
	data = response.json()

	for post in data[:5]:
		print(post["id"], post["title"])
else:
	print("Request failed")
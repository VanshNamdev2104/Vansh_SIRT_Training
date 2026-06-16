import requests
url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)
data = response.json()

n = 5
for i in range(n):
    print(f"POST ID {data[i]['id']} Title: {data[i]['title']}")
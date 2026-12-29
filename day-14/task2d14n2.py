import requests
import time

urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3"
]

for url in urls:
    response = requests.get(url)
    print(f"{url} -> Status: {response.status_code}")
    time.sleep(2)  # wait 2 seconds before the next request
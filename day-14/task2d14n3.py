import requests

url = "https://httpbin.org/headers"
headers = {
    "User-Agent": "MyStudyBot/1.0"
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    print("Server received headers:")
    print(data["headers"])
else:
    print("Request failed with status:", response.status_code)
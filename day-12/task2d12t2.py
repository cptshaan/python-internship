import requests

url = "https://httpbin.org/status/404"

try:
    response = requests.get(url)
    print("Status code:", response.status_code)

    if response.status_code == 404:
        print("Error: Resource not found (404).")
    elif response.status_code != 200:
        print(f"Error: Request failed with status {response.status_code}.")
except requests.RequestException as e:
    print("Request error:", e)
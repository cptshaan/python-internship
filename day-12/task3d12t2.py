import requests

url = input("Enter website URL (e.g. https://www.github.com): ")

try:
    response = requests.get(url, timeout=10)
    if response.status_code == 200:
        print("Website is Online")
    else:
        print(f"Website is Offline (Status code: {response.status_code})")
except requests.exceptions.RequestException as e:
    print("Website is Offline (Invalid URL or connection failed)")
    print("Details:", e)
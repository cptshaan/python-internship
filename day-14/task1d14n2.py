import requests
from bs4 import BeautifulSoup

url = "https://example.com"
response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    # Main title text
    title = soup.find("h1")
    if title:
        print("Main Title:", title.text.strip())

    # Destination URL of the link on the page
    link = soup.find("a")
    if link:
        print("Link Destination:", link["href"])
else:
    print("Request failed with status:", response.status_code)
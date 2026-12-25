import requests

def get_post_details(post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        print("Failed with status:", response.status_code)
        return None

post = get_post_details(12)
print(post)
from bs4 import BeautifulSoup

html_content = """
<div class="profile-card">
    <h2 id="name">Aman Gupta</h2>
    <p class="role">Software Engineer</p>
    <p class="location">Pune, India</p>
</div>
"""

soup = BeautifulSoup(html_content, "html.parser")

# Search by ID
name = soup.find(id="name").text
print("Name:", name)

# Search by class name
role = soup.find(class_="role").text
print("Role:", role)

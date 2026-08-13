import requests
from bs4 import BeautifulSoup

url = "https://www.python.org/blogs/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html5lib")

print("Python Blog Titles:\n")

for title in soup.select("h3"):
    print(title.get_text(strip=True))

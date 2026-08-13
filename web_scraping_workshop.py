import requests
from bs4 import BeautifulSoup

url = "https://www.python.org/blogs/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html5lib")

print("Python Blog Titles:\n")

titles = soup.select("ul.list-recent-posts li h3")

for title in titles:
    print(title.get_text(strip=True))

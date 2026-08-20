import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://www.wikipedia.org/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers, timeout=10)
soup = BeautifulSoup(response.text, "html.parser")

print("Status Code:", response.status_code)
print()

print("First 3 Paragraphs:")
paragraphs = soup.find_all("p")

for paragraph in paragraphs[:3]:
    print(paragraph.get_text(" ", strip=True))
    print()

print("Image URLs:")
images = soup.find_all("img")

for image in images:
    src = image.get("src")
    if src:
        print(urljoin(url, src))

print()

links = soup.find_all("a")
print("Total Number of Links:", len(links))
print()

print("Headings:")
headings = soup.find_all(["h1", "h2", "h3"])

for heading in headings:
    print(heading.name.upper() + ":", heading.get_text(" ", strip=True))

print()

print("Languages:")
languages = soup.select(".central-featured-lang")

for language in languages:
    language_name = language.find("strong")
    if language_name:
        print(language_name.get_text(" ", strip=True))
        print("Amruta ashok Lotale S097")

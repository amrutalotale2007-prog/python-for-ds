import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://www.facebook.com/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers, timeout=10)

print("Status Code:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

if soup.title:
    print("Page Title:", soup.title.get_text(strip=True))
else:
    print("Page Title: No title found")

print("\nHeadings:")

for heading in soup.find_all("h1"):
    print("Heading:", heading.get_text(" ", strip=True))

print("\nFirst 5 Links:")

for link in soup.find_all("a", href=True)[:5]:
    link_text = link.get_text(" ", strip=True)
    full_url = urljoin(url, link["href"])

    print("Link Text:", link_text)
    print("URL:", full_url)
    print()
    print("Amruta ashok Lotale S097")

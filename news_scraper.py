import requests
from bs4 import BeautifulSoup

# BBC UK homepage
url = "https://www.bbc.co.uk/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Try both <h3> and <h2> to find headlines
h3_tags = soup.find_all("h3")
h2_tags = soup.find_all("h2")

# Combine text from tags
all_headlines = [tag.get_text(strip=True) for tag in h3_tags + h2_tags]

# Remove duplicates and get top 10
unique_headlines = []
for headline in all_headlines:
    if headline not in unique_headlines:
        unique_headlines.append(headline)
    if len(unique_headlines) == 10:
        break

# Save to file
with open("headlines.txt", "w", encoding="utf-8") as f:
    for i, headline in enumerate(unique_headlines, 1):
        print(f"{i}. {headline}")
        f.write(f"{i}. {headline}\n")

print("✅ Top 10 headlines saved to headlines.txt")

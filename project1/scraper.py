import requests
import pandas as pd
from bs4 import BeautifulSoup

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

books = []

for page in range(1, 51):
    url = base_url.format(page)

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    all_books = soup.find_all("article", class_="product_pod")

    for book in all_books:
        title = book.h3.a["title"]

        price = book.find("p", class_="price_color").text.strip()

        rating = book.find("p")["class"][1]

        availability = book.find(
            "p",
            class_="instock availability"
        ).text.strip()

        books.append([
            title,
            price,
            rating,
            availability
        ])

df = pd.DataFrame(
    books,
    columns=[
        "Title",
        "Price",
        "Rating",
        "Availability"
    ]
)

df.to_csv("books_dataset.csv", index=False)

print(f"Total Books Scraped: {len(df)}")
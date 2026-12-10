
import requests
import pandas as pd
import time
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# Website URL
BASE_URL = "https://books.toscrape.com/"
url = BASE_URL

# Store extracted data
books_data = []

# Convert star ratings into numbers
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

print("Starting Web Scraping Project...\n")

# Scrape all available pages
while url:

    print("Scraping:", url)

    try:
        response = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0 (compatible; CodeAlphaStudent/1.0)"},
            timeout=20
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.content, "html.parser")

        # Find all book cards
        books = soup.select("article.product_pod")

        for book in books:

            # Extract title
            title = book.select_one("h3 a")["title"]

            # Extract price
            price_text = book.select_one(
                "p.price_color"
            ).get_text(strip=True)

            price = float(
                price_text.replace("£", "").replace("Â", "")
            )

            # Extract rating
            rating_class = book.select_one(
                "p.star-rating"
            )["class"][1]

            rating = rating_map.get(rating_class, 0)

            # Extract availability
            availability = book.select_one(
                "p.instock.availability"
            ).get_text(strip=True)

            # Extract book URL
            book_link = book.select_one("h3 a")["href"]
            book_url = urljoin(url, book_link)

            # Store information
            books_data.append({
                "Book Title": title,
                "Price (£)": price,
                "Rating": rating,
                "Availability": availability,
                "Book URL": book_url
            })

        # Find next page
        next_button = soup.select_one("li.next a")

        if next_button:
            url = urljoin(url, next_button["href"])
            time.sleep(0.5)
        else:
            url = None

    except requests.RequestException as error:
        print("Website connection error:", error)
        break

    except (AttributeError, KeyError, IndexError, ValueError) as error:
        print("Data extraction error:", error)
        break

# Convert data into DataFrame
if books_data:

    df = pd.DataFrame(books_data)

    # Save as CSV file
    df.to_csv("books_data.csv", index=False, encoding="utf-8-sig")

    print("\nScraping Completed Successfully!")
    print("Total Books Collected:", len(df))
    print("\nFirst 5 Records:")
    print(df.head())

    print("\nDataset saved as books_data.csv")

else:
    print("No data collected. Please check the website connection.")

import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://books.toscrape.com/"

# Send request
response = requests.get(url)

# Check connection
if response.status_code == 200:

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all book containers
    books = soup.find_all("article", class_="product_pod")

    # Empty list
    book_data = []

    # Loop through books
    for book in books:

        # Extract book title
        title = book.h3.a["title"]

        # Extract price
        price = book.find("p", class_="price_color").text

        # Extract availability
        availability = book.find("p", class_="instock availability").text.strip()

        # Extract rating
        rating_tag = book.find("p", class_="star-rating")

        # Get all classes
        rating_classes = rating_tag["class"]

        # Second class contains rating
        rating = rating_classes[1]

        # Store data
        single_book = {
            "Book Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating
        }

        # Add to list
        book_data.append(single_book)

    # Create DataFrame
    df = pd.DataFrame(book_data)

    # Print output
    print(df)

else:
    print("Failed to connect to website")
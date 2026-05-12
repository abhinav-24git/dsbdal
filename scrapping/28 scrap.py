# import requests
# import pandas as pd
# from bs4 import BeautifulSoup

# url = "https://webscraper.io/test-sites/e-commerce/static/computers/laptops"

# response = requests.get(url)

# if response.status_code == 200:
#     html_content = response.text
#     soup = BeautifulSoup(html_content, 'html.parser')
#     products = soup.find_all("div", class_="col-sm-4 col-lg-4 col-md-4")
#     product_data = []

#     for product in products:

#         name = product.find("a", class_="title").text.strip()
#         price = product.find("h4", class_="price float-end card-title pull-right").text.strip()
#         description = product.find("p", class_="description card-text").text.strip()
#         reviews = product.find("p", class_="review-count float-end").text.strip()
#         rating_tag = product.find("div", class_="rating")
#         stars = rating_tag.find_all("span", class_="ws-icon ws-icon-star")
#         rating = len(stars)

#         single_product = {
#             "Product Name" : name,
#             "Price" : price,
#             "Description" : description,
#             "Reviews" : reviews,
#             "Rating" : rating
#         }
#         product_data.append(single_product)

#     df = pd.DataFrame(product_data)
#     print(df)

# else:
#     print(f"Failed to retrieve the webpage. Status code: {response.status_code}")

import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://webscraper.io/test-sites/e-commerce/static/computers/laptops"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

products = soup.find_all("div", class_="thumbnail")

product_data = []

for product in products:

    name = product.find("a", class_="title").text.strip()

    price = product.find("h4", class_="price").text.strip()

    description = product.find("p", class_="description").text.strip()

    reviews = product.find("p", class_="review-count").text.strip()

    stars = product.find_all("span", class_="ws-icon-star")

    rating = len(stars)

    single_product = {
        "Product Name": name,
        "Price": price,
        "Description": description,
        "Reviews": reviews,
        "Rating": rating
    }

    product_data.append(single_product)

df = pd.DataFrame(product_data)

print(df)
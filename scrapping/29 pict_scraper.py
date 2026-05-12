# import requests
# from bs4 import BeautifulSoup
# import pandas as pd

# # PICT website URL
# url = "https://pict.edu/"

# # Send request
# response = requests.get(url)

# # Check response status
# if response.status_code == 200:

#     # Parse HTML
#     soup = BeautifulSoup(response.text, "html.parser")

#     # Find announcement/news sections
#     notices = soup.find_all("div", class_="card-body")

#     # Empty list
#     notice_data = []

#     # Loop through notices
#     for notice in notices:

#         # Extract title
#         title_tag = notice.find("h5")

#         if title_tag:
#             title = title_tag.text.strip()
#         else:
#             title = "No Title"

#         # Extract paragraph/comment
#         para_tag = notice.find("p")

#         if para_tag:
#             description = para_tag.text.strip()
#         else:
#             description = "No Description"

#         # Store data
#         single_notice = {
#             "Title": title,
#             "Description": description
#         }

#         notice_data.append(single_notice)

#     # Create DataFrame
#     df = pd.DataFrame(notice_data)

#     # Print data
#     print(df)

# else:
#     print("Failed to connect to website")










# import requests
# from bs4 import BeautifulSoup
# import pandas as pd

# # Website URL
# url = "https://pict.edu/"

# # Headers to mimic browser
# headers = {
#     "User-Agent": "Mozilla/5.0"
# }

# # Send request
# response = requests.get(url, headers=headers)

# # Print status code
# print("Status Code:", response.status_code)

# # If request successful
# if response.status_code == 200:

#     # Parse HTML
#     soup = BeautifulSoup(response.text, "html.parser")

#     # Print page title
#     print("Website Title:")
#     print(soup.title.text)

# else:
#     print("Failed to connect to website")



# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import pandas as pd
# import time

# # Start Chrome browser
# driver = webdriver.Chrome()

# # Open PICT website
# driver.get("https://pict.edu/")

# # Wait for page to load
# time.sleep(5)

# # Print page title
# print("Website Title:")
# print(driver.title)

# # Find all paragraph tags
# paragraphs = driver.find_elements(By.TAG_NAME, "p")

# # Empty list
# data = []

# # Extract paragraph text
# for para in paragraphs:

#     text = para.text.strip()

#     # Ignore empty text
#     if text != "":

#         single_data = {
#             "Content": text
#         }

#         data.append(single_data)

# # Create DataFrame
# df = pd.DataFrame(data)

# # Print extracted content
# print(df)

# # Close browser
# driver.quit()


from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

# Open Chrome browser
driver = webdriver.Chrome()

# Open PICT website
driver.get("https://pict.edu/")

# Wait for user to manually pass verification
input("After website loads completely and verification is done, press ENTER...")

# Print actual page title
print("Website Title:")
print(driver.title)

# Find all paragraph tags
paragraphs = driver.find_elements(By.TAG_NAME, "p")

# Empty list
data = []

# Extract paragraph text
for para in paragraphs:

    text = para.text.strip()

    # Ignore empty text
    if text != "":

        single_data = {
            "Content": text
        }

        data.append(single_data)

# Create DataFrame
df = pd.DataFrame(data)

# Print extracted content
print(df)

# Close browser
driver.quit()
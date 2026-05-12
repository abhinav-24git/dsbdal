# import requests   # for sending request

# # Steam review API URL
# url = "https://store.steampowered.com/appreviews/730?json=1"

# # Get data from website 
# data = requests.get(url).json()

# # Get all reviews
# reviews = data["reviews"]

# # Loop through reviews
# for r in reviews:

#     # Customer name / steam id
#     customer = r["author"]["steamid"]

#     # Review comment
#     comment = r["review"]

#     # Rating
#     rating = "Positive" if r["voted_up"] else "Negative"

#     # Review tag / score
#     tags = r["weighted_vote_score"]

#     # Print output
#     print("Customer:", customer)
#     print("Rating:", rating)
#     print("Tags:", tags)
#     print("Comment:", comment[:100])   # first 100 characters
#     print("-" * 40)

import requests
import pandas as pd

url = "https://store.steampowered.com/appreviews/730?json=1"

response = requests.get(url)

if response.status_code == 200:

    data = response.json()

    review_data = []

    for review in data["reviews"]:

        review_text = review["review"]

        steam_id = review["author"]["steamid"]

        if review["voted_up"]:
            rating = "Recommended"
        else:
            rating = "Not Recommended"

        language = review["language"]

        single_review = {
            "Steam ID": steam_id,
            "Rating": rating,
            "Language": language,
            "Review": review_text
        }

        review_data.append(single_review)

    df = pd.DataFrame(review_data)

    print(df)

else:
    print("Failed to fetch data")
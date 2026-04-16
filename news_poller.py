import requests
import time

while True:

    url = "https://newsapi.org/v2/everything"
    params = {
        "q": "technology",
        "apiKey": "8bf2313aa6744e049b3d057dbdd8a49a"
    }

    response = requests.get(url, params=params)
    data = response.json()
    #print(data)

    # titles = []
    # for item in data['articles']:
    #     title = item.get("title")
    #     if title:
    #         titles.append(title)

    print(data["articles"])
    time.sleep(900)
from dotenv import load_dotenv
import os
import requests
import json


def get_available_locations():
    response = requests.get(url + "trends/available", headers=headers)
    if response.status_code == 200:
        locations = response.json()
        with open('response/available_locations.json', 'w') as file:
            json.dump(locations, file, indent=4)
        print("Available locations saved to available_locations.json")
    else:
        print(f"{response.status_code}: {response.text}")


def check_if_woeid_exists(woeid):
    with open('response/available_locations.json', 'r') as file:
        available_locations = json.load(file)
        for loc in available_locations:
            if loc['woeid'] == woeid:
                return True
        return False

def get_trending_posts(woeid):
    if check_if_woeid_exists(woeid):
        querystring = {"woeid": woeid}
    else:
        return None
    response = requests.get(url+"trends/", headers=headers, params=querystring)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"{response.status_code}: {response.text}")
        return None


def handle_trending(woeid):
    trending_posts = get_trending_posts(woeid)

    if trending_posts:
        trends = trending_posts[0]['trends']
        trends.sort(
            key=lambda t: int(t.get('tweet_volume', 0)) if t.get('tweet_volume') is not None else float('-inf'),
            reverse=True
        )

        for trend in trends:
            print(f"Name: {trend['name']}, Tweet Volume: {trend['tweet_volume']}, URL: {trend['url']}")
        # Save the trending topics to a file
        with open('response/trending_topics.json', 'w') as file:
            json.dump(trending_posts, file, indent=4)
        print("Trending topics saved to trending_topics.json")
    else:
        print("Failed to retrieve trending posts")


if __name__ == "__main__":
    load_dotenv()
    url = "https://twitter-v24.p.rapidapi.com/"
    headers = {
        "x-rapidapi-host": "twitter-v24.p.rapidapi.com",
        "x-rapidapi-key": os.getenv("THEOLDBIRDV2_APIKEY")
    }

    #get_available_locations()
    handle_trending(1)
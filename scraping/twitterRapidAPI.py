from dotenv import load_dotenv
import os
import requests
import json

def get_trending_posts(woeid):
    querystring = {"woeid": woeid}
    url = "https://twitter-v24.p.rapidapi.com/trends/"
    headers = {
        "x-rapidapi-host": "twitter-v24.p.rapidapi.com",
        "x-rapidapi-key": os.getenv("THEOLDBIRDV2_APIKEY")
    }

    response = requests.get(url, headers=headers, params=querystring)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"{response.status_code}: {response.text}")
        return None


if __name__ == "__main__":
    load_dotenv()
    trending_posts = get_trending_posts(1)

    if trending_posts:
        trends = trending_posts[0]['trends']
        for trend in trends:
            print(f"Name: {trend['name']}, Tweet Volume: {trend['tweet_volume']}, URL: {trend['url']}")
        # Save the trending topics to a file
        with open('response/trending_topics.json', 'w') as file:
            json.dump(trending_posts, file, indent=4)
        print("Trending topics saved to trending_topics.json")
    else:
        print("Failed to retrieve trending posts")
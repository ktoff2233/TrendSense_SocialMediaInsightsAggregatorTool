import requests
import json

def get_trending_posts(woeid):
    url = "https://twitter154.p.rapidapi.com/trends/?woeid="+woeid
    headers = {
        "x-rapidapi-host": "twitter154.p.rapidapi.com",
        "x-rapidapi-key": "001d21b326msh71461b637c1460ap142af4jsn22781d7e9014"
    }
    
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        return None


if __name__ == "__main__":
    trending_posts = get_trending_posts(1)

    if trending_posts:
        trends = trending_posts[0]['trends']
        for trend in trends:
            print(f"Name: {trend['name']}, Tweet Volume: {trend['tweet_volume']}, URL: {trend['url']}")
        # Save the trending topics to a file
        with open('scraping/response/trending_topics.json', 'w') as file:
            json.dump(trending_posts, file, indent=4)
        print("Trending topics saved to trending_topics.json")
    else:
        print("Failed to retrieve trending posts")
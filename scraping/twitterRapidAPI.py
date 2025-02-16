from dotenv import load_dotenv
import codecs
import os
import requests
import json


def get_available_locations() -> None:
    response = requests.get(url + "trends/available", headers=headers)
    if response.status_code == 200:
        locations = response.json()
        with open('response/available_locations.json', 'w', encoding='utf-8') as file:
            json.dump(locations, file, indent=4)
        print("Available locations saved to available_locations.json")
    else:
        print(f"{response.status_code}: {response.text}")


def check_if_woeid_exists(woeid: str) -> bool:
    with open('response/available_locations.json', 'r') as file:
        available_locations = json.load(file)
        for loc in available_locations:
            if loc['woeid'] == woeid:
                return True
        return False

def get_trending_posts(woeid: str) -> dict | None:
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


def write_trending(woeid: str) -> None:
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
        with open('response/trending_topics.json', 'w', encoding='utf-8') as file:
            json.dump(trending_posts, file, indent=4)
        print("Trending topics saved to trending_topics.json")
    else:
        print("Failed to retrieve trending posts")


def get_tweets_query(query: str, limit: int) -> dict | None:
    if limit > 50:
        print("ERROR: limit must be <= 50")
        exit(1)

    querystring = {"query": query, "section": "top", "limit": str(limit)}
    response = requests.get(url + "search/", headers=headers, params=querystring)
    if response.status_code == 200:
        reply = response.json()
        return reply['data']['search_by_raw_query']['search_timeline']['timeline']['instructions'][0]['entries'][1:limit]
    else:
        print(f"{response.status_code}: {response.text}")
        return None


def extract_tweet_text_of_trend(trend_name: str) -> None:
    try:
        with open("response/search_res/trend_"+trend_name+".json", "r") as file:
            tweets = json.load(file)
    except FileNotFoundError:
        print(f"{trend_name} not found")
        return None

    with open("response/search_res/text/trend_"+trend_name+"_tweet_texts.txt", "w", encoding='utf-8') as tweet_texts:
        print(f"Extracting tweet text of {trend_name} trend")
        for tweet in tweets:
            if not tweet['entryId'].startswith('tweet'):
                continue
            try:
                full_text = tweet['content']['itemContent']['tweet_results']['result']['legacy']['full_text']
            except KeyError:
                full_text = tweet['content']['itemContent']['tweet_results']['result']['tweet']['legacy']['full_text']
            words = full_text.split()
            words_without_link = words[:-1]
            text = ' '.join(words_without_link)
            tweet_texts.write(text + "\n")


def extract_all_trending_tweet_text() -> None:
    with open("response/trending_topics.json", "r") as file:
        trending_topics = json.load(file)
        trends = trending_topics[0]['trends']
        for trend in trends:
            trend_name = trend['name']
            extract_tweet_text_of_trend(trend_name)


def search_tweets_specific_trend(trend_name: str, limit: int) -> None:
    print(f"Saving {trend_name} trend tweet metadata")
    with open("response/search_res/trend_"+trend_name+".json", "w") as res_file:
        search_results = get_tweets_query(trend_name, limit)
        json.dump(search_results, res_file, indent=4)


def search_tweets_trending(limit: int) -> None:
    with open("response/trending_topics.json", "r") as file:
        trending_topics = json.load(file)
        trends = trending_topics[0]['trends']
        for trend in trends:
            trend_name = trend['name']
            search_tweets_specific_trend(trend_name, limit)


if __name__ == "__main__":
    load_dotenv()
    url = "https://twitter-v24.p.rapidapi.com/"
    headers = {
        "x-rapidapi-host": "twitter-v24.p.rapidapi.com",
        "x-rapidapi-key": os.getenv("THEOLDBIRDV2_APIKEY")
    }

    #get_available_locations()
    #write_trending(1)
    search_tweets_trending(50)
    extract_all_trending_tweet_text()

    #search_tweets_specific_trend("#Sanremo2025", 50)
    #extract_tweet_text_of_trend("#Sanremo2025")
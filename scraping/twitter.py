import tweepy
import json

API_KEY = 'sc2vG2isOTxOImL3zLm0vtwx2'
API_SECRET_KEY = 'gR2VOZkBC1b5OGsvQZ6HbeEOVpnOQwuuDh1Y0KUsulhOTWTmRP'
ACCESS_TOKEN = '1889182284621684736-vn0yM1ACAE2azNP1B1SMZ9IQRCf4az'
ACCESS_TOKEN_SECRET = 'HwfvwIkvO96GERiqsBuzxIGYLEhhTp6fHn1esTyxUcmdc'
BEARER_TOKEN = 'AAAAAAAAAAAAAAAAAAAAAOU3zAEAAAAAukkJSH6tRMGnQkv81H928BZg5o8%3D3yNyhhKnhYAwpAzNGL3nP1nDUgWozfO9frQRP9tl09Qr7SUTR8'

# Authenticate to Twitter
auth = tweepy.OAuth1UserHandler(API_KEY, API_SECRET_KEY, ACCESS_TOKEN, ACCESS_TOKEN_SECRET)
# Create an API object
api = tweepy.API(auth)
# Verify the credentials
try:
    api.verify_credentials()
    print("Authentication OK")
except:
    print("Error during authentication")

# With Tweepy which works with the Twitter API: we have access to the functions: https://docs.tweepy.org/en/stable/api.html#trends
# API.available_trends()
#   Returns the locations that Twitter has trending topic information for. 
#   The response is an array of “locations” that encode the location’s WOEID 
#   (a Yahoo! Where On Earth ID) and some other human-readable information such as a 
#   canonical name and country the location belongs in.

# API.closest_trends(lat,long)
#   Returns the locations that Twitter has trending topic information for, closest to a specified location.
#   The response is an array of “locations” that encode the location’s WOEID (a Yahoo! Where On Earth ID)

# API.get_place_trends(id *, exclude)
#   Returns the top 50 trending topics for a specific WOEID, if trending information is available for it.
#   The response is an array of “trend” objects that encode the name of the trending topic, 
#   the query parameter that can be used to search for the topic on Twitter Search, and the Twitter Search URL.
#   This information is cached for 5 minutes. Requesting more frequently than that will not return any more data,
# Get the trending topics (Requires Paid X API)
client = tweepy.Client(API_KEY, API_SECRET_KEY, ACCESS_TOKEN, ACCESS_TOKEN_SECRET)
WOEID = 1
trendingTopics = api.get_place_trends(WOEID)
# Save the trending topics to a file
with open('response/trending_topics.json', 'w') as file:
    json.dump(trendingTopics, file, indent=4)
print("Trending topics saved to trending_topics.json")


# We can also search for popular tweets containing a specific keyword using the search_tweets() function. This way we 
# can get the most popular tweets related to a specific topic. So an advertiser can have a list of search terms they
# want to track and get the most popular tweets related to those terms.
# This is only available with the highest tier of the Twitter API, which even then provides very strict limits on the number of requests.
def get_trending_posts(keyword, count=10):
    # Search for tweets containing the keyword
    tweets = api.search_tweets(q=keyword, count=count, result_type='popular', tweet_mode='extended')
    trending_posts = []
    for tweet in tweets:
        trending_posts.append({
            'user': tweet.user.screen_name,
            'text': tweet.full_text,
            'retweets': tweet.retweet_count,
            'favorites': tweet.favorite_count,
            'created_at': tweet.created_at
        })
    return trending_posts

# Example usage
keyword = "Python"
trending_posts = get_trending_posts(keyword)
# Save the trending posts to a file
with open('trending_posts.json', 'w') as file:
    json.dump(trending_posts, file, indent=4)
print("Trending posts saved to trending_posts.json")
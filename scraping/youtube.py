import os
import requests
import json
import datetime
import pytz
from dotenv import load_dotenv


class YouTubeAPI:
    trending_video_ids = []
    videos_data = []

    def __init__(self):
        load_dotenv()
        self.url = "https://youtube138.p.rapidapi.com"
        self.headers = {
            "x-rapidapi-host": "youtube138.p.rapidapi.com",
            "x-rapidapi-key": os.getenv("APIKEY")
        }

    def get_trend_video_ids(self) -> None:
        """Saves video IDs of each trending video to `self.trending_video_ids` list
        :return: `self.trending_video_ids`
        """
        response = requests.get(self.url + '/v2/trending', headers=self.headers)
        if response.status_code == 200:
            trends = response.json()['list']
            for trend in trends:
                self.trending_video_ids.append(trend['videoId'])
        else:
            print(f"{response.status_code}: {response.text}")


if __name__ == "__main__":
    yt_api = YouTubeAPI()
    yt_api.get_trend_video_ids()
    print(yt_api.trending_video_ids)
import os
import pprint
import requests
from dotenv import load_dotenv

import helpers


class TikTokAPI:
    def __init__(self):
        load_dotenv()
        self.url = "https://tiktok-private1.p.rapidapi.com/"
        self.headers = {
            "x-rapidapi-host": "tiktok-private1.p.rapidapi.com",
            "x-rapidapi-key": os.getenv("APIKEY")
        }
        self.videos_data = []


    def get_trending_videos(self, region: str="US") -> None:
        response = requests.get(self.url + "creator/recommend", headers=self.headers, params={"region": region})
        if response.status_code != 200:
            print(f"{response.status_code}: {response.text}")
            return

        video_list = response.json()["aweme_list"]
        for video in video_list:
            print("Extracting data from video "+video["aweme_id"])
            video_data = {
                "id": video["aweme_id"],
                "author": video["author"]["nickname"],
                "author_bio": video["author"]["signature"],
                "author_region": video["author"]["region"],
                "date": helpers.epoch_to_UTC_datetime(video["create_time"]),
                "desc": video["desc"],
                "lang": video["desc_language"],
                "play_count": video["statistics"]["play_count"],
                "like_count": video["statistics"]["digg_count"],
                "comment_count": video["statistics"]["comment_count"],
                "comments": []
            }
            self.videos_data.append(video_data)


if __name__ == "__main__":
    tiktok = TikTokAPI()
    tiktok.get_trending_videos(region="US")
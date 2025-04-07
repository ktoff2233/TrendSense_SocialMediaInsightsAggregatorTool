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

    def add_comments(self, vid_id: str, count: int = 30):
        params = {
            "aweme_id": vid_id,
            "count": count,
            "cursor": "0"
        }
        response = requests.get(self.url + "comments", headers=self.headers, params=params)
        if response.status_code != 200:
            print(f"{response.status_code}: {response.text}")
            return

        comments = []
        comment_list = response.json()["comments"]
        for comment in comment_list:
            comments.append(comment["text"])

        # print(comments)
        for video in self.videos_data:
            if video["id"] == vid_id:
                video["comments"] = comments

    def get_trending_videos(self, region: str = "US") -> None:
        response = requests.get(self.url + "creator/recommend", headers=self.headers, params={"region": region})
        if response.status_code != 200:
            print(f"{response.status_code}: {response.text}")
            return

        video_list = response.json()["aweme_list"]
        for video in video_list:
            print("Extracting data from video " + video["aweme_id"])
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

            try:
                video_url = video["video"]["play_addr_bytevc1"]["url_list"][0]
            except KeyError:
                video_url = video["video"]["play_addr"]["url_list"][0]
            video_data["url"] = video_url

            sticker_texts = []
            if video["interaction_stickers"]:
                for sticker in video["interaction_stickers"]:
                    try:
                        sticker_texts.append(sticker["text_info"])
                    except KeyError:
                        continue
            video_data["sticker_texts"] = sticker_texts
            self.videos_data.append(video_data)


#if __name__ == "__main__":
    #tiktok = TikTokAPI()
    #tiktok.get_trending_videos(region="US")
    #tiktok.add_comments(id="7466965990987975982", count=30)
    #for vid in tiktok.videos_data:
    #pprint.pprint(vid)

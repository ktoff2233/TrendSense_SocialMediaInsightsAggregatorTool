import os
import requests
import json
from datetime import datetime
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


    # def get_video_datav2(self, video_id: str) -> dict:
    #     """Gets relevant video data of video with given `video_id`. Uses "Video details(v2)" endpoint.
    #     :param video_id: String
    #     :return: Dictionary
    #     """
    #     query = {"video_id":video_id, "hl":"en"}
    #     response = requests.get(self.url + '/v2/video-details', headers=self.headers, params=query)
    #     if response.status_code == 200:
    #         video = {}
    #         video_response = response.json()
    #         video["title"] = video_response["title"]
    #         video.setdefault("author", {})["name"] = video_response["author"]
    #         video.setdefault("author", {})["verified"] = video_response["authorVerified"]
    #         video["subscriber_text"] = video_response["subCountText"]
    #         video["like_count"] = video_response["likeCount"]
    #         video["view_count"] = video_response["viewCount"]
    #         # Convert from epoch to UTC date and time in ISO format
    #         epoch_time = video_response["published"]
    #         utc_time = datetime.fromtimestamp(epoch_time, tz=pytz.UTC)
    #         video["published_date"] = utc_time.isoformat()
    #         video["length_secs"] = video_response["lengthSeconds"]
    #         video["thumbnail_url"] = video_response["videoThumbnails"][0]["url"]
    #         video["genre"] = video_response["genre"]
    #         video["description"] = video_response["description"]
    #         for keyword in video_response["keywords"]:
    #             video["keywords"].append(keyword)
    #         video["family_friendly"] = video_response["isFamilyFriendly"]
    #         return video
    #     else:
    #         print(f"{response.status_code}: {response.text}")


    def get_video_data(self, video_id: str) -> dict:
        """Gets relevant video data of video with given `video_id`. Uses "Video details" endpoint.
        :param video_id: String
        :return: Dictionary
        """
        query = {"id":video_id, "hl":"en", "gl":"US"}
        response = requests.get(self.url + '/video/details/', headers=self.headers, params=query)
        if response.status_code == 200:
            video = {}
            video_response = response.json()
            video["title"] = video_response["title"]
            video.setdefault("author", {})["name"] = video_response["author"]["title"]
            # video.setdefault("author", {})["verified"] = video_response["author"]["isVerified"]
            # video["subscriber_text"] = video_response["author"]["stats"]["subscribersText"]
            video["like_count"] = video_response["stats"]["likes"]
            video["comment_count"] = video_response["stats"]["comments"]
            video["view_count"] = video_response["stats"]["views"]
            # Convert from epoch to UTC date and time in ISO format
            epoch_time = video_response["publishedTimestamp"]
            utc_time = datetime.fromtimestamp(epoch_time, tz=pytz.UTC)
            video["published_date"] = utc_time.isoformat()
            video["length_secs"] = video_response["lengthSeconds"]
            video["thumbnail_url"] = video_response["thumbnails"][-1]["url"]
            video["description"] = video_response["description"]
            video["keywords"] = []
            video["url"] = "https://www.youtube.com/watch?v="+video_id
            for keyword in video_response["keywords"]:
                video["keywords"].append(keyword)
            return video
        else:
            print(f"{response.status_code}: {response.text}")


    def download_trending_videos_data(self):
        for video_id in self.trending_video_ids:
            self.videos_data.append(self.get_video_data(video_id))
            print(f"{video_id} done")
        timestamp = datetime.now(tz=pytz.UTC).strftime("%d-%m-%y_%H-%M-%S")
        with open(f"response/youtube/trend-{timestamp}", "w", encoding="utf-8") as f:
            json.dump(self.videos_data, f, indent=4)


# if __name__ == "__main__":
#     # yt_api = YouTubeAPI()
#     yt_api.get_trend_video_ids()
#     yt_api.download_trending_videos_data()
#     print(yt_api.trending_video_ids)
#     print(yt_api.get_video_data('kJQP7kiw5Fk'))
#     for videoId in yt_api.trending_video_ids:
#        yt_api.get_video_data(videoId)
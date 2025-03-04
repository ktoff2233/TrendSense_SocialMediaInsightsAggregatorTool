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


    def get_video_data(self, video_id: str) -> dict:
        """Gets relevant video data of video with given `video_id`.
        :param video_id: String
        :return: Dictionary
        """
        query = {"video_id":video_id, "hl":"en"}
        response = requests.get(self.url + '/v2/video-details', headers=self.headers, params=query)
        print("Starting")
        if response.status_code == 200:
            video = {}
            video_response = response.json()
            video["title"] = video_response["title"]
            print("Title")
            video.setdefault("author", {})["name"] = video_response["author"]
            print("Author")
            video.setdefault("author", {})["verified"] = video_response["authorVerified"]
            print("Verified")
            video["subscriber_text"] = video_response["subCountText"]
            print("Subscribers")
            video["like_count"] = video_response["likeCount"]
            print("Likes")
            video["view_count"] = video_response["viewCount"]
            print("Views")
            # Convert from epoch to UTC date and time in ISO format
            epoch_time = video_response["published"]
            print(epoch_time)
            utc_time = datetime.fromtimestamp(epoch_time, tz=pytz.UTC)
            video["published_date"] = utc_time.isoformat()
            print("Published Date")
            video["length_secs"] = video_response["lengthSeconds"]
            print("Length Secs")
            video["thumbnail_url"] = video_response["videoThumbnails"][0]["url"]
            print("Thumbnail URL")
            video["genre"] = video_response["genre"]
            print("Genre")
            video["description"] = video_response["description"]
            print("Description")
            for keyword in video_response["keywords"]:
                video["keywords"].append(keyword)
            print("Keywords")
            video["family_friendly"] = video_response["isFamilyFriendly"]
            print("Family Friendly")
            return video
        else:
            print(f"{response.status_code}: {response.text}")


    def download_video_data(self):
        for video_id in self.trending_video_ids:
            self.videos_data.append(self.get_video_data(video_id))
        with open(f"response/youtube/trend-{datetime.now(tz=pytz.UTC).isoformat()}", "w", encoding="utf-8") as f:
            json.dump(self.videos_data, f, indent=4)


if __name__ == "__main__":
    yt_api = YouTubeAPI()
    #yt_api.get_trend_video_ids()
    #print(yt_api.trending_video_ids)
    print(yt_api.get_video_data('kJQP7kiw5Fk'))
    #for videoId in yt_api.trending_video_ids:
    #    yt_api.get_video_data(videoId)
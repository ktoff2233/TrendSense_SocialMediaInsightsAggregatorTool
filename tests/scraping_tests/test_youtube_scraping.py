import unittest
from unittest.mock import patch, MagicMock
from datetime import datetime
import pytz
from scraping.youtube import YouTubeAPI  # Make sure to import your actual module

class TestYoutube(unittest.TestCase):

    @patch("requests.get")
    def test_get_trend_video_ids(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "list": [
                {"videoId": "q3w6twzewe"},
                {"videoId": "ze4z235aff"}
            ]
        }
        mock_get.return_value = mock_response
        yt_api = YouTubeAPI()
        yt_api.get_trend_video_ids()
        mock_get.assert_called_once_with(yt_api.url + '/v2/trending', headers=yt_api.headers)
        self.assertEqual(yt_api.trending_video_ids, ["q3w6twzewe", "ze4z235aff"])

    @patch("requests.get")
    def test_get_video_datav2_valid(self, mock_get):
        # Prepare mock response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "title": "Test Video",
            "author": "Test Author",
            "authorVerified": True,
            "subCountText": "1M",
            "likeCount": 1000,
            "viewCount": 1000000,
            "published": 1618875600,
            "lengthSeconds": 12345,
            "videoThumbnails": [{"url": "http://thumbnail.url"}],
            "genre": "Music",
            "description": "Test video description",
            "keywords": ["test", "video"],
            "isFamilyFriendly": True
        }
        mock_get.return_value = mock_response

        # Instantiate the YouTubeAPI object and call the method
        yt_api = YouTubeAPI()
        video_data = yt_api.get_video_datav2("video123")

        mock_get.assert_called_once_with(yt_api.url + '/v2/video-details', headers=yt_api.headers, params={"video_id":"video123", "hl":"en"})
        # Assert the video data is parsed correctly
        self.assertEqual(video_data["title"], "Test Video")
        self.assertEqual(video_data["author"]["name"], "Test Author")
        self.assertTrue(video_data["author"]["verified"])
        self.assertEqual(video_data["subscriber_text"], "1M")
        self.assertEqual(video_data["like_count"], 1000)
        self.assertEqual(video_data["view_count"], 1000000)
        self.assertEqual(video_data["published_date"], datetime(2021, 4, 19, 23, 40, 0, tzinfo=pytz.UTC).isoformat())
        self.assertEqual(video_data["length_secs"], 12345)
        self.assertEqual(video_data["thumbnail_url"], "http://thumbnail.url")
        self.assertEqual(video_data["genre"], "Music")
        self.assertEqual(video_data["description"], "Test video description")
        self.assertTrue(video_data["family_friendly"])

    @patch("requests.get")
    def test_get_video_data(self, mock_get):
        # Prepare mock response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "title": "Test Video",
            "author": {"title": "Test Author"},
            "stats": {
                "likes": 1000,
                "comments": 200,
                "views": 1000000
            },
            "publishedTimestamp": 1618875600,  # 18th April 2021
            "lengthSeconds": 180,
            "thumbnails": [{"url": "http://thumbnail.url"}],
            "description": "Test video description",
            "keywords": ["test", "video"]
        }
        mock_get.return_value = mock_response

        # Instantiate the YouTubeAPI object and call the method
        yt_api = YouTubeAPI()
        video_data = yt_api.get_video_data("video123")
        mock_get.assert_called_once_with(yt_api.url + '/video/details/', headers=yt_api.headers, params={"id":"video123", "hl":"en", "gl":"US"})
        # Assert the video data is parsed correctly
        self.assertEqual(video_data["title"], "Test Video")
        self.assertEqual(video_data["author"]["name"], "Test Author")
        self.assertEqual(video_data["like_count"], 1000)
        self.assertEqual(video_data["view_count"], 1000000)
        self.assertEqual(video_data["published_date"], datetime(2021, 4, 19, 23, 40, 0, tzinfo=pytz.UTC).isoformat())
        self.assertEqual(video_data["thumbnail_url"], "http://thumbnail.url")
        self.assertEqual(video_data["description"], "Test video description")
        self.assertEqual(video_data["keywords"], ["test", "video"])


if __name__ == '__main__':
    unittest.main()

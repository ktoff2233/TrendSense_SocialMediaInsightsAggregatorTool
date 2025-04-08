import '../styles/Graphs.css';
import React, { useState, useEffect } from 'react';
import BarChartPopup from './BarChartPopup.jsx';

function Graphs({ labels = [], socialMedia = "Twitter", timePeriod = "weekly", dataType="Trending Posts", queryLimit=200, trendLimit=50}) {
  const [modal, setModal] = useState(false);
  const [selectedTrend, setSelectedTrend] = useState(null);
  const [trendData, setTrendData] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const [graphName, setGraphName] = useState("");
  const [xAxis, setXAxis] = useState("");
  const [yAxis, setYAxis] = useState("");
  const [xDataVar, setXDataVar] = useState("");
  const [yDataVar, setYDataVar] = useState("");


  const toggleModal = () => { setModal(!modal); };

  const handleCardClick = () => {
    toggleModal();
    fetchTwitterTrendingPostsData();
  };


  const fetchTwitterTrendingPostsData = async () => {
    setLoading(true);
    setError(null);

    try {
      setGraphName("Top Trends");
      setXAxis("Trend Name");
      setYAxis("Engagement");
      setXDataVar("trend_name");
      setYDataVar("totalEngagement");

      const response = await fetch(`http://localhost:8000/get_twitter_trend_data?platform=${socialMedia}&time_period=${timePeriod}&query_limit=${queryLimit}`);
      if (!response.ok) {
        throw new Error('Failed to fetch trends');
      }

      const data = await response.json();
      console.log(data)

      const summedData = data.map((trend) => {
        const totalEngagement = trend.favourite_count + (trend.reply_count * 1.5) + (trend.retweet_count * 1.2) + (trend.tweet_post_volume * 1.3);
        return {
          trend_name: trend.tweet_name,
          totalEngagement
        };
      });
      const topTrends = summedData
          .sort((a, b) => b.totalEngagement - a.totalEngagement)
          .slice(0, trendLimit);

      setTrendData(topTrends);
    } catch (error) {
      console.error('Error fetching trend data:', error);
      setError(error.message);
    } finally {
      setLoading(false);
    }
  };

  const fetchYouTubeData = async () => {
    setLoading(true);
    setError(null);

    try {
      setGraphName("Top Trends");
      setXAxis("Trend Name");
      setYAxis("Engagement");
      setXDataVar("trend_name");
      setYDataVar("totalEngagement");

      const response = await fetch(`http://localhost:8000/get_youtube_trend_data?platform=${socialMedia}&time_period=${timePeriod}&query_limit=${queryLimit}`);
      if (!response.ok) {
        throw new Error('Failed to fetch trends');
      }

      const data = await response.json();

      const summedData = data.map((trend) => {
        const totalEngagement = trend.view_count + (trend.comment_count * 1.5) + (trend.like_count * 1.3);
        return {
          trend_name: trend.video_title,
          totalEngagement
        };
      });
      const topTrends = summedData
          .sort((a, b) => b.totalEngagement - a.totalEngagement)
          .slice(0, trendLimit);

      setTrendData(topTrends);
    } catch (error) {
      console.error('Error fetching trend data:', error);
      setError(error.message);
    } finally {
      setLoading(false);
    }
  };

  const fetchTikTokData = async () => {
    setLoading(true);
    setError(null);

    try {
      setGraphName("Top Trends");
      setXAxis("Trend Name");
      setYAxis("Engagement");
      setXDataVar("trend_name");
      setYDataVar("totalEngagement");

      const response = await fetch(`http://localhost:8000/get_tiktok_trend_data?platform=${socialMedia}&time_period=${timePeriod}&query_limit=${queryLimit}`);
      if (!response.ok) {
        throw new Error('Failed to fetch trends');
      }

      const data = await response.json();

      const summedData = data.map((trend) => {
        const totalEngagement = trend.play_count + (trend.comment_count * 1.5) + (trend.like_count * 1.3);
        return {
          trend_name: trend.author,
          totalEngagement
        };
      });
      const topTrends = summedData
          .sort((a, b) => b.totalEngagement - a.totalEngagement)
          .slice(0, trendLimit);

      setTrendData(topTrends);
    } catch (error) {
      console.error('Error fetching trend data:', error);
      setError(error.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (modal) {
      if (socialMedia === 'Twitter' && dataType === "Trending Posts") {
        fetchTwitterTrendingPostsData();
      } else if (socialMedia === 'YouTube' && dataType === "Trending Posts") {
        fetchYouTubeData();
      }
      else if (socialMedia === 'TikTok'&& dataType === "Trending Posts"){
        fetchTikTokData();
      }
    }
  }, [modal, timePeriod, socialMedia, dataType]);

  return (
      <>
        <div className="graphs" onClick={handleCardClick}>
          {labels.map((label, index) => (
              <div key={index} className="graph-wrapper">
                <h4 className="graph-title">{label}</h4>
                <div className="graph"></div>
              </div>
          ))}
        </div>

        {modal && (
            <div className="modal">
              <div className="overlay"></div>
              <div className="modal-content">
                <BarChartPopup
                    trend_name={graphName}
                    data={trendData}
                    xLabel={xAxis}
                    yLabel={yAxis}
                    xData={xDataVar}
                    yData={yDataVar}
                />
                <button className="close-modal" onClick={toggleModal}>×</button>
              </div>
            </div>
        )}
      </>
  );
}

export default Graphs;

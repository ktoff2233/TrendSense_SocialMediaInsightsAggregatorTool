import '../styles/Graphs.css';
import React, { useState, useEffect } from 'react';
import BarChartPopup from './BarChartPopup.jsx';
import BubbleChart from './BubbleChart.jsx'; // Make sure this import path is correct

function Graphs({
  label = "Graph",
  socialMedia = "Twitter",
  timePeriod = "weekly",
  dataType = "Trending Posts",
  queryLimit = 200,
  trendLimit = 50,
  chartTitle = null
}) {
  const [modal, setModal] = useState(false);
  const [trendData, setTrendData] = useState([]);
  const [postData, setPostData] = useState({});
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
  };

  const fetchSafetyCategories = async () => {
    let url = `http://localhost:8000/get_trend_by_safety_categories/?platform=${socialMedia}`;
    fetch(url)
        .then((res) => res.json())
        .then((data) => {
          const safetyData = data
              .map((item) => item.safety_categories.split(',').map((cat) => cat.trim()))
              .flat();
          setTrendData(safetyData);
        })
        .catch((error) => console.error('Error fetching safety categories:', error));
  };

  const fetchCategories = async () => {
    let url = `http://localhost:8000/get_trend_by_categories/?platform=${socialMedia}`;
    fetch(url)
        .then((res) => res.json())
        .then((data) => {
          const nonSafetyData = data
              .map((item) => item.categories.split(',').map((cat) => cat.trim()))
              .flat();
          setTrendData(nonSafetyData);
        })
        .catch((error) => console.error('Error fetching non-safety categories:', error));
  };
  
  const fetchTrendsData = async () => {
    setLoading(true);
    setError(null);
  
    try {
      const url = `http://127.0.0.1:8000/get_trends/?platform=${socialMedia}`;
      const response = await fetch(url);
      if (!response.ok) throw new Error('Failed to fetch trends');
      const data = await response.json();
  
      const categories = new Set();
      const safetyCategories = new Set();
      const postsByCategory = {};
  
      data.forEach(trend => {
        // Normalize categories and safety_categories
        const trendCategories = Array.isArray(trend.categories) ? trend.categories : trend.categories.split(',').map(c => c.trim());
        const trendSafetyCategories = Array.isArray(trend.safety_categories) ? trend.safety_categories : trend.safety_categories.split(',').map(c => c.trim());
  
        trendCategories.forEach(category => {
          categories.add(category);
  
          if (!postsByCategory[category]) {
            postsByCategory[category] = [];
          }
  
          // Simulated post placeholder (you might replace this with actual posts if available)
          const mockPost = {
            trend_name: trend.trend_name,
            summary: trend.summary,
            favorite_count: Math.floor(Math.random() * 1000), // Example metric
            urls: trend.urls
          };
  
          postsByCategory[category].push(mockPost);
        });
  
        trendSafetyCategories.forEach(safetyCategory => {
          safetyCategories.add(safetyCategory);
        });
      });
  
      // Sort and slice top 5 posts for each category
      const topPostsByCategory = {};
      Object.entries(postsByCategory).forEach(([category, posts]) => {
        topPostsByCategory[category] = posts
          .sort((a, b) => b.favorite_count - a.favorite_count)
          .slice(0, 5);
      });
  
      setTrendData([...categories]);
      setPostData(topPostsByCategory);
    } catch (error) {
      console.error('Error fetching trend data:', error);
      setError(error.message);
    } finally {
      setLoading(false);
    }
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
      if (!response.ok) throw new Error('Failed to fetch trends');
      const data = await response.json();

      const summedData = data.map(trend => ({
        trend_name: trend.tweet_name,
        totalEngagement: trend.favourite_count + (trend.reply_count * 1.5) + (trend.retweet_count * 1.2)
      }));

      setTrendData(summedData.sort((a, b) => b.totalEngagement - a.totalEngagement).slice(0, trendLimit));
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
      if (!response.ok) throw new Error('Failed to fetch trends');
      const data = await response.json();

      const summedData = data.map(trend => ({
        trend_name: trend.video_title,
        totalEngagement: trend.view_count + (trend.comment_count * 1.5) + (trend.like_count * 1.3)
      }));

      setTrendData(summedData.sort((a, b) => b.totalEngagement - a.totalEngagement).slice(0, trendLimit));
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
      if (!response.ok) throw new Error('Failed to fetch trends');
      const data = await response.json();

      const summedData = data.map(trend => ({
        trend_name: trend.author,
        totalEngagement: trend.play_count + (trend.comment_count * 1.5) + (trend.like_count * 1.3)
      }));

      setTrendData(summedData.sort((a, b) => b.totalEngagement - a.totalEngagement).slice(0, trendLimit));
    } catch (error) {
      console.error('Error fetching trend data:', error);
      setError(error.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    setTrendData([]);
    setPostData([]);
    if (modal) {
      fetchTrendsData();
      setTrendData([]);
      if (socialMedia === 'Twitter' && dataType === "Trending Posts") {
        fetchTwitterTrendingPostsData();
      } else if (socialMedia === 'YouTube' && dataType === "Trending Posts") {
        fetchYouTubeData();
      } else if (socialMedia === 'TikTok' && dataType === "Trending Posts") {
        fetchTikTokData();
      }else if (dataType === "Safety Categories") {
        fetchSafetyCategories()
      } else if (dataType === "Categories") {
        fetchCategories();
      }
    }
  }, [modal, timePeriod, socialMedia, dataType]);

  return (
    <>
      <div className="graphs">
        <div className="graph-wrapper" onClick={handleCardClick}>
          <h4 className="graph-title">{label}</h4>
          <div className="graph"></div>
        </div>
      </div>

      {modal && (
        <div className="modal">
          <div className="overlay"></div>
          <div className="modal-content">
            {error && <div className="error-message">Error: {error}</div>}
            {(dataType === "Categories"  || dataType === "Safety Categories")&& chartTitle ? (
              <BubbleChart
              data={trendData}          // This is the category list
              chartTitle={chartTitle}
              postData={postData}       // This holds top 5 posts per category
            />
            ) : (
              trendData.length > 0 && (
                <BarChartPopup
                  trend_name={graphName}
                  data={trendData}
                  xLabel={xAxis}
                  yLabel={yAxis}
                  xData={xDataVar}
                  yData={yDataVar}
                />
              )
            )}
            <button className="close-modal" onClick={toggleModal}>×</button>
          </div>
        </div>
      )}
    </>
  );
}

export default Graphs;

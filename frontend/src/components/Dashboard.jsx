import React, { useState, useEffect, useRef } from 'react';

import TrendingCard from './TrendingCard';
import '../styles/Dashboard.css';
// do not import react router dom, it breaks everything
import StatCard from './StatCard';
import ChatAssistant from './ChatAssistant';
import Graph from "./Graphs.jsx";

const Dashboard = ({ searchTerm, socialMedia, timePeriod, setTimePeriod,queryLimit}) => {

// state tracking for chatbox
  const [openChat,setOpenChat] = useState(false);
  const [trends, setTrends] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [currentPage, setCurrentPage] = useState(1);
  const trendsPerPage = 30; // Number of trends per page
  const [offset, setOffset] = useState(0);
  const [generalCategoryFilter, setGeneralCategoryFilter] = useState("");
  const [safetyCategoryFilter, setSafetyCategoryFilter] = useState("");
  const platforms = ["Twitter", "YouTube", "TikTok"];
  const GENERAL_CATEGORIES = [
    "Sports", "News", "Politics", "Games", "Entertainment",
    "Fashion", "Music", "Comedy", "Meme", "Video", "Technology",
    "Business", "Environmental Awareness", "Climate Change Concerns", "Other"
  ];

  const SAFETY_CATEGORIES = [
    "Adult & Explicit Sexual Content",
    "Arms & Ammunition",
    "Crime & Harmful Acts to Individuals and Society and Human Right Violations",
    "Death Injury, or Military Conflict",
    "Online Piracy",
    "Hate Speech & Acts of Aggression",
    "Obscenity and Profanity",
    "Illegal Drugs/Tobacco/E-Cigarettes/Vaping/Alcohol",
    "Spam or Harmful Content",
    "Terrorism",
    "Sensitive Social Issues",
    "Environmental Misinformation",
    "Eco-Terrorism",
    "Other"
  ];


    const fetchTrends = async () => {
      if (!socialMedia) {
        setError("Please select a social media platform.");
        setLoading(false);
        return;
      }

      setLoading(true);
      setError(null);
      try {
        let url = `http://localhost:8000/get_trends/?platform=${socialMedia}`;
        if (timePeriod)
          url += `&time_period=${timePeriod}`;
        url += `&query_limit=${trendsPerPage}`;
        url += `&offset=${offset}`;
        if (generalCategoryFilter) {
          url += `&category_filter=${encodeURIComponent(generalCategoryFilter)}`;
        }
        if (safetyCategoryFilter) {
          url += `&safety_category_filter=${encodeURIComponent(safetyCategoryFilter)}`;
        }

        const response = await fetch(url);

        if (!response.ok) {
          const errorText = await response.text(); // Get error details
          throw new Error(`Failed to fetch trends: ${errorText}`);
        }

        const data = await response.json();
        setTrends(data || []);
      } catch (error) {
        console.error('Error fetching trends:', error);
        setError(error.message);
      } finally {
        setLoading(false);
      }
    };
  const fetch_all_trends = async () => {
    setLoading(true);
    setError(null);

    let allTrends = [];

    try {
      const fetchPromises = platforms.map(async (plat) => {
        let url = `http://localhost:8000/get_trends/?platform=${plat}`;
        if (timePeriod) url += `&time_period=${timePeriod}`;
        url += `&query_limit=10`;
        url += `&offset=${offset}`;
        if (generalCategoryFilter) {
          url += `&category_filter=${encodeURIComponent(generalCategoryFilter)}`;
        }
        if (safetyCategoryFilter) {
          url += `&safety_category_filter=${encodeURIComponent(safetyCategoryFilter)}`;
        }

        const response = await fetch(url);
        if (!response.ok) {
          const errorText = await response.text();
          throw new Error(`Failed to fetch trends for ${plat}: ${errorText}`);
        }

        const data = await response.json();

        // ✅ Add platform info to each trend object
        const trendsWithPlatform = data.map(trend => ({
          ...trend,
          platform: plat,
        }));

        allTrends = [...allTrends, ...trendsWithPlatform];
      });

      await Promise.all(fetchPromises);

      setTrends(allTrends); // Set the fetched trends into state
    } catch (error) {
      console.error('Error in fetching all trends:', error);
      setError("An error occurred while fetching all trends.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetch_all_trends();
  }, [timePeriod, queryLimit, offset, generalCategoryFilter, safetyCategoryFilter]);
  useEffect(() => {
    fetchTrends();
  }, [socialMedia, timePeriod, queryLimit, offset,generalCategoryFilter,safetyCategoryFilter]);


  const filteredTrends = trends.filter(trend =>
      trend.trend_name.toLowerCase().includes(searchTerm.toLowerCase())  // Use trend_name instead of title
  );

  // Pagination handlers
  const handleNextPage = () => {
    if (filteredTrends.length >= trendsPerPage) {
      setCurrentPage((prev) => prev + 1);
      setOffset((prev) => prev + trendsPerPage);
    }
  };

  const handlePreviousPage = () => {
    if (currentPage > 1) {
      setCurrentPage((prev) => prev - 1);
      setOffset((prev) => prev - trendsPerPage);
    }
  };
  useEffect(() => {
    setCurrentPage(1);
    setOffset(0);
  }, [generalCategoryFilter, safetyCategoryFilter]);

  const [safetyCategories, setSafetyCategories] = useState([]);
  const [trendCategories, settrendCategories] = useState([]);
  const groupByPlatform = (trends) => {
    return trends.reduce((acc, trend) => {
      const platform = trend["platform"] || 'Unknown';
      if (!acc[platform]) acc[platform] = [];
      acc[platform].push(trend);
      return acc;
    }, {});
  };

  const groupedTrends = groupByPlatform(trends);
  return (
      <div className="dashboard">
        {socialMedia == null || !platforms.includes(socialMedia) ? (
            <>
              <h1>Top Trends Overview</h1>
              <div className="trending-posts">
                <h2>Trending Posts</h2>
                <select value={timePeriod} onChange={(e) => setTimePeriod(e.target.value)}>
                  <option value="daily">Daily</option>
                  <option value="weekly">Weekly</option>
                  <option value="monthly">Monthly</option>
                  <option value="yearly">Yearly</option>
                </select>
                <select
                    value={generalCategoryFilter}
                    onChange={(e) => setGeneralCategoryFilter(e.target.value)}
                >
                  <option value="">View Trends by Category</option>
                  {GENERAL_CATEGORIES.map((cat) => (
                      <option key={cat} value={cat}>{cat}</option>
                  ))}
                </select>

                <select
                    value={safetyCategoryFilter}
                    onChange={(e) => setSafetyCategoryFilter(e.target.value)}
                >
                  <option value="">View trends by Safety Category</option>
                  {SAFETY_CATEGORIES.map((cat) => (
                      <option key={cat} value={cat}>{cat}</option>
                  ))}
                </select>
              </div>
              <div className="graph-section">
                <Graph label={'Trending Posts'}
                       socialMedia={socialMedia}
                       dataType="Trending Posts"
                       queryLimit={queryLimit}


                />
                <Graph label={'Trending Categories'}
                       socialMedia={socialMedia}
                       dataType="Categories"
                       queryLimit={queryLimit}
                       chartTitle="Trending Categories"


                />
                <Graph label={'Trending Safety Categories'}
                       socialMedia={socialMedia}
                       dataType="Safety Categories"
                       queryLimit={queryLimit}
                       chartTitle="Safety Categories"
                />

              </div>
              {Object.keys(groupedTrends).map((platform) => (

                  <div key={platform}>
                    <h3>{platform}</h3> {/* Display the platform name */}
                    <div className="trending-cards">
                      {groupedTrends[platform].map((trend) => (
                          <TrendingCard
                              key={trend.trend_id}
                              trend_id={trend.trend_id}
                              trend_name={trend.trend_name}
                              rating={trend.rating}
                              opportunity={trend.opportunity}
                              risk={trend.risk}
                              sentiment={trend.sentiment}
                              branding_strategy={trend.branding_strategy || ''}
                              categories={trend.categories}
                              safety_categories={trend.safety_categories || []}
                              urls={trend.urls}
                              created_at={trend.created_at}
                              summary={trend.summary}
                              searchTerm={searchTerm}
                          />
                      ))}
                    </div>
                  </div>

              ))}


            </>

        ) : (<> <h1>{socialMedia}</h1>

              <div className="trending-posts">
                <h2>Trending Posts</h2>
                <select value={timePeriod} onChange={(e) => setTimePeriod(e.target.value)}>
                  <option value="daily">Daily</option>
                  <option value="weekly">Weekly</option>
                  <option value="monthly">Monthly</option>
                  <option value="yearly">Yearly</option>
                </select>
                <select
                    value={generalCategoryFilter}
                    onChange={(e) => setGeneralCategoryFilter(e.target.value)}
                >
                  <option value="">View Trends by Category</option>
                  {GENERAL_CATEGORIES.map((cat) => (
                      <option key={cat} value={cat}>{cat}</option>
                  ))}
                </select>

                <select
                    value={safetyCategoryFilter}
                    onChange={(e) => setSafetyCategoryFilter(e.target.value)}
                >
                <option value="">View trends by Safety Category</option>
                  {SAFETY_CATEGORIES.map((cat) => (
                      <option key={cat} value={cat}>{cat}</option>
                  ))}
                </select>
              </div>
              <div className="graph-section">
                <Graph label={'Trending Posts'}
                       socialMedia={socialMedia}
                       dataType="Trending Posts"
                       queryLimit={queryLimit}


                />
                <Graph label={'Trending Categories'}
                       socialMedia={socialMedia}
                       dataType="Categories"
                       queryLimit={queryLimit}
                       chartTitle="Trending Categories"


                />
                <Graph label={'Trending Safety Categories'}
                       socialMedia={socialMedia}
                       dataType="Safety Categories"
                       queryLimit={queryLimit}
                       chartTitle="Safety Categories"
                />

              </div>
              <div className="trending-cards">

                {filteredTrends.map((trend, index) => (
                    <TrendingCard
                        key={trend.trend_id}
                        trend_id={trend.trend_id}
                        trend_name={trend.trend_name}
                        rating={trend.rating}
                        opportunity={trend.opportunity}
                        risk={trend.risk}
                        sentiment={trend.sentiment}
                        branding_strategy={trend.branding_strategy || ''}
                        categories={trend.categories}
                        safety_categories={trend.safety_categories || []}
                        urls={trend.urls}
                        created_at={trend.created_at}
                        summary={trend.summary}
                        searchTerm={searchTerm}
                    />
                ))}
              </div>

              {/* Pagination Controls */}
              <div className="pagination-controls">
                <button onClick={handlePreviousPage} disabled={currentPage === 1}>
                  Previous
                </button>
                <span>Page {currentPage}</span>
                <button onClick={handleNextPage} disabled={filteredTrends.length < trendsPerPage}>
                  Next
                </button>
              </div>

              {/* Assistant Button */}
              <div className='assistant-box' onClick={() => setOpenChat(prev => !prev)}>
                <p className="assistant-text">
                  {openChat ? 'X' : 'TS'}
                </p>
              </div>

              {openChat && <ChatAssistant />}
            </>
        )}
      </div>
  );
}

export default Dashboard;

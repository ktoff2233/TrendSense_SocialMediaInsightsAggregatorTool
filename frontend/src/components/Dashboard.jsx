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
  const [trends, setTrends] = useState([]); // State for trends
  const [loading, setLoading] = useState(true); // State for loading
  const [error, setError] = useState(null); // State for errors
  const [currentPage, setCurrentPage] = useState(1); // Current page
  const trendsPerPage = 30; // Number of trends per page
  const [offset, setOffset] = useState(0);
  const [generalCategoryFilter, setGeneralCategoryFilter] = useState("");
  const [safetyCategoryFilter, setSafetyCategoryFilter] = useState("");
  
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

   useEffect(() => {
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

     fetchTrends();
   }, [socialMedia, timePeriod, queryLimit, offset,generalCategoryFilter,safetyCategoryFilter]);

  /* Filters the trends array to include only trends whose title contains the search term */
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

  useEffect(() => {
    // Fetch data for safety categories
    fetch('http://localhost:8000/get_trend_safety_categories?query_limit=103')
      .then((res) => res.json())
      .then((data) => {
        const safetyData = data
          .map((item) => item.safety_categories.split(',').map((cat) => cat.trim()))
          .flat();
        setSafetyCategories(safetyData);
      })
      .catch((error) => console.error('Error fetching safety categories:', error));

    // Fetch data for non-safety categories
    fetch('http://localhost:8000/get_trend_categories?query_limit=103')
      .then((res) => res.json())
      .then((data) => {
        const nonSafetyData = data
          .map((item) => item.categories.split(',').map((cat) => cat.trim()))
          .flat();
        settrendCategories(nonSafetyData);
      })
      .catch((error) => console.error('Error fetching non-safety categories:', error));
  }, []);

  return (
      <div className="dashboard">
        {socialMedia == null ? (
        <>
          <h1>Top Trends Overview</h1>
          <div className="top-trends-overview">
        </div>
      </>

          ) : ( <> <h1>{socialMedia}</h1>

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
        {/*<div className="stats">*/}
        {/*  <StatCard title="Views" value={150000} change={28000}></StatCard>*/}
        {/*  <StatCard title="Likes" value={12445} change={1020}></StatCard>*/}
        {/*  <StatCard title="Clicks" value={1800} change={100}></StatCard>*/}
        {/*</div>*/}
        <div className="graph-section">
        <Graph label={'Trending Posts'}
                socialMedia={socialMedia}
                dataType="Trending Posts"
                queryLimit={queryLimit}

        />
        <Graph label={'Trending Categories'}
                socialMedia={socialMedia}
                dataType="Trending Posts"
                queryLimit={queryLimit}
                bubbleData={safetyCategories} chartTitle="Safety Categories" 

        />
        <Graph label={'Trending Safety Categories'}
                socialMedia={socialMedia}
                dataType="Trending Posts"
                queryLimit={queryLimit} 
                bubbleData={trendCategories} chartTitle="Trending Categories"/>

        </div>
        <div className="trending-cards">
          
          {filteredTrends.map((trend, index) => (
              <TrendingCard
                  key={trend.trend_id}
                  trend_id={trend.trend_id}  // Pass trend_id as trend_id
                  trend_name={trend.trend_name}  // Pass trend_name as trend_name
                  rating={trend.rating}  // Pass rating
                  opportunity={trend.opportunity}  // Pass opportunity
                  risk={trend.risk}  // Pass ris
                  sentiment={trend.sentiment}  // Pass sentiment
                  branding_strategy={trend.branding_strategy || ''}  // Pass branding strategy
                  //general_impact={trend.general_impact || ''}
                  categories={trend.categories}  // Directly pass categories (array)
                  safety_categories={trend.safety_categories || []}  // Directly pass safety_categories (array)
                  urls={trend.urls}  // Pass URLs
                  created_at={trend.created_at}  // Pass created_at
                  summary={trend.summary}  // Pass summary
                  searchTerm={searchTerm}  // Pass searchTerm for highlighting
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

import React, { useState, useEffect } from 'react';
import TrendingCard from './TrendingCard';
import '../styles/Dashboard.css';
import { useParams } from 'react-router-dom';

import StatCard from './StatCard';

const Dashboard = ({ searchTerm, socialMedia, timePeriod, setTimePeriod,queryLimit, offset }) => {
// state tracking for chatbox
  const [openChat,setOpenChat] = useState(false);
  const [chatInput, setChatInput] = useState('');
  const [chatMessages, setChatMessages] = useState([]);
  const [trends, setTrends] = useState([]); // State for trends
  const [loading, setLoading] = useState(true); // State for loading
  const [error, setError] = useState(null); // State for errors

  const handleSendMessage = () => {
    if (chatInput.trim() === '') return;

    setChatMessages(prev => [...prev, { sender: 'user', text: chatInput }]);
    setChatInput(''); // clear input

    // Simulate AI response (Replace with an API call)
    setTimeout(() => {
      setChatMessages(prev => [...prev, { sender: 'ai', text: "Thanks for your message!" }]);
    }, 500);
  };
// clear inputs
  const clearChat = () => {
    setChatMessages([]);
  };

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
         if (timePeriod) url += `&time_period=${timePeriod}`;
         if (queryLimit) url += `&query_limit=${queryLimit}`;
         if (offset) url += `&offset=${offset}`;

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
   }, [socialMedia, timePeriod, queryLimit, offset]);

  /* Filters the trends array to include only trends whose title contains the search term */
  const filteredTrends = trends.filter(trend =>
      trend.trend_name.toLowerCase().includes(searchTerm.toLowerCase())  // Use trend_name instead of title
  );

  return (
      <div className="dashboard">
        {socialMedia == null ? (<h1>Hi Group 20!</h1>) : (<h1>{socialMedia}</h1>)}

        <div className="trending-posts">
          <h2>Trending Posts</h2>
          <select value={timePeriod} onChange={(e) => setTimePeriod(e.target.value)}>
            <option value="daily">Daily</option>
            <option value="weekly">Weekly</option>
            <option value="monthly">Monthly</option>
            <option value="yearly">Yearly</option>
          </select>
        </div>
        <div className="stats">
          <StatCard title="Views" value={150000} change={28000}></StatCard>
          <StatCard title="Likes" value={12445} change={1020}></StatCard>
          <StatCard title="Clicks" value={1800} change={100}></StatCard>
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

        {/* Assistant Button */}
        <div className='assistant-box' onClick={() => setOpenChat(prev => !prev)}>
          <p className="assistant-text">
            {openChat ? 'X' : 'TS'}
          </p>
        </div>

        {openChat && (
            <div className="chat-box">
              <div className="chat-header">AI Assistant
                <button className="clear-btn" onClick={clearChat}>Clear</button>
              </div>
              <div className="chat-body">
                {chatMessages.map((msg, index) => (
                    <p key={index} className={msg.sender === 'user' ? 'user-msg' : 'ai-msg'}>
                      {msg.text}
                    </p>
                ))}
              </div>
              <div className="chat-input-area">
                <input
                    type="text"
                    value={chatInput}
                    onChange={(e) => setChatInput(e.target.value)}
                    onKeyDown={(e) => {
                      if (e.key === 'Enter') {
                        e.preventDefault(); // prevents line breaks or form submission
                        handleSendMessage();
                      }
                    }}
                    placeholder="Type a message..."
                />
                <button onClick={handleSendMessage}>Send</button>
              </div>
            </div>
        )}
      </div>
  );
};

export default Dashboard;

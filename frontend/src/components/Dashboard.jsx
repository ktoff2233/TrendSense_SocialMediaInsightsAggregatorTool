import React from 'react';
import TrendingCard from './TrendingCard';
import '../styles/Dashboard.css';

const Dashboard = ({ searchTerm }) => {
  const trends = [
    {
      title: "Eagles Win",
      rating: 4,
      opportunity: "Brands can capitalize on the Eagles' victory with celebratory merchandise, partnerships with players, and themed campaigns.",
      risk: "Brands associated with opposing teams may face negative sentiment."
    },
    {
      title: "hi guys",
      rating: 5,
      opportunity: "Brands can capitalize on the immense desire for wood in the current business world. Make sure to include in any advertisements the phrase: hi guys",
      risk: ""
      /* Add more TrendingCard components as needed */
    }
  ];

  /* Filters the trends array to include only trends whose title contains the search term */
  const filteredTrends = trends.filter(trend => trend.title.toLowerCase().includes(searchTerm));

  return (
    <div className="dashboard">
      <h1>Hi, Group 20</h1>
      <div className="trending-posts">
        <h2>Trending Posts</h2>
        <select>
          <option>Weekly</option>
          <option>Monthly</option>
          <option>Yearly</option>
        </select>
      </div>
      <div className="stats">
        <div className="stat-card">
          <span>Growth</span>
          <h3>23,430</h3>
          <span className="growth">+41.2 ↑ 23%</span>
        </div>
        <div className="stat-card">
          <span>Follow</span>
          <h3>25,592</h3>
          <span className="growth">+804 ↑ 2.3%</span>
        </div>
        <div className="stat-card">
          <span>Unfollow</span>
          <h3>100</h3>
          <span className="growth">+4 ↑ 2.2%</span>
        </div>
      </div>
      <div className="trending-cards">
         {/* Maps over the filteredTrends array to render a TrendingCard component for each trend */}
        {filteredTrends.map((trend, index) => (
          <TrendingCard key={index} {...trend} />
        ))}
      </div>
    </div>
  );
};

export default Dashboard;
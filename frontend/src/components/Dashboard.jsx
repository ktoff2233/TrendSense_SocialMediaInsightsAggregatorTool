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
      title: "Barbiecore Fashion Boom",
      rating: 5,
      opportunity: "Brands can leverage the Barbiecore trend with pink-themed apparel, collaborations, and nostalgic marketing campaigns.",
      risk: "Oversaturation of pink branding may lead to consumer fatigue."
    },
    {
      title: "AI-Generated Art Debate",
      rating: 3,
      opportunity: "Tech and design brands can engage audiences with AI-powered creative tools and discussions on digital artistry.",
      risk: "Concerns over copyright and job displacement may lead to backlash."
    },
    {
      title: "Pumpkin Spice Season Returns",
      rating: 4,
      opportunity: "Food and beverage brands can introduce new pumpkin spice products and capitalize on the seasonal craze.",
      risk: "Some consumers may find the trend overused and predictable."
    },
    {
      title: "Taylor Swift’s Tour Craze",
      rating: 5,
      opportunity: "Brands can partner with Swifties through themed promotions, exclusive merchandise, and fan engagement campaigns.",
      risk: "High demand and ticket pricing controversies could spark frustration among fans."
    },
    {
      title: "Eco-Friendly Packaging Push",
      rating: 4,
      opportunity: "Brands can highlight sustainable packaging initiatives to appeal to environmentally conscious consumers.",
      risk: "Greenwashing concerns may lead to skepticism if not executed authentically."
    }
  ];
  /* Filters the trends array to include only trends whose title contains the search term */
  const filteredTrends = trends.filter(trend => trend.title.toLowerCase().includes(searchTerm));

  return (
    <div className="dashboard">
      <h1>Hi Group 20!</h1>
      <div className="trending-posts">
        <h2>Trending Posts</h2>
        <select>
          <option>Daily</option>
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
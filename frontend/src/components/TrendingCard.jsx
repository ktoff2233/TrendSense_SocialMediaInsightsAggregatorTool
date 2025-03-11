import React from 'react';
import '../styles/TrendingCard.css';

const TrendingCard = ({ title, rating, opportunity, risk, searchTerm, onClick }) => {
    
  // Function to highlight the search term in the title
  const highlightSearchTerm = (text) => {
    if (!searchTerm) return text;
    const parts = text.split(new RegExp(`(${searchTerm})`, 'gi'));
    return parts.map((part, index) =>
      part.toLowerCase() === searchTerm.toLowerCase() ? (
        <span key={index} style={{ backgroundColor: 'lightgrey', fontSize: 'inherit'}}>{part}</span> // Highlight the matching part
      ) : (
        part
      )
    );
  };

  return (
    <div className="trending-card" onClick={() => onClick({ title, rating, opportunity, risk })}>
      <div className="card-header">
        <span>Global Trending</span>
        <h3>{highlightSearchTerm(title)}</h3>
        <div className="rating">
          {[...Array(5)].map((_, i) => (
            <span key={i} className={i < rating ? 'star filled' : 'star'}>★</span>
          ))}
        </div>
      </div>
      <div className="card-content">
        <div className="opportunity">
          <h4 style={{ color: 'green' }}>Opportunity:</h4>
          <p>{opportunity}</p>
        </div>
        <div className="risk">
          <h4 style={{ color: 'red' }}>Risk:</h4>
          <p>{risk}</p>
        </div>
        <button className="create-post-btn"
                onClick={() => window.open("https://x.com", "_blank")}>
          Create Post
        </button>
      </div>
    </div>
  );
};

export default TrendingCard
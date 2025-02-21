import React from 'react'
import { Twitter } from 'lucide-react'
import '../styles/TrendingCard.css'

const TrendingCard = ({ title, rating, opportunity, risk }) => {
  return (
    <div className="trending-card">
      <div className="card-header">
        <span>Global Trending</span>
        <h3>{title}</h3>
        <div className="rating">
          {[...Array(5)].map((_, i) => (
            <span key={i} className={i < rating ? 'star filled' : 'star'}>★</span>
          ))}
        </div>
      </div>
      <div className="card-content">
        <div className="opportunity">
          <h4 style={{color : 'green'}}>Opportunity:</h4>
          <p>{opportunity}</p>
        </div>
        <div className="risk">
          <h4 style={{color: 'red'}}>Risk:</h4>
          <p>{risk}</p>
        </div>
        <button className="create-post-btn"
<<<<<<< HEAD
        onClick={() => window.open("https://x.com", "_blank")}>
=======
                onClick={() => window.open("https://x.com", "_blank")}>
>>>>>>> 95cb0b3bb3f4ba1380be075d001897b669ced195
          Create Post
        </button>
      </div>
    </div>
  )
}

export default TrendingCard
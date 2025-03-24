import React, { useState } from 'react';
import '../styles/TrendingCard.css';
import '../styles/Modal.css';
import Popup from './Popup';
export const TrendingCard = ({ trendId, title, rating, opportunity, risk, searchTerm, category, safetyCategories = [], url, post_date, ai_summary }) => {
  
  // Function to highlight the search term in the title
  const highlightSearchTerm = (text) => {
    if (!searchTerm) return text;
    const parts = text.split(new RegExp(`(${searchTerm})`, 'gi'));
    return parts.map((part, index) => 
      part.toLowerCase() === searchTerm.toLowerCase() ? (
        <span key={index} style={{ backgroundColor: 'lightgrey', fontSize: 'inherit' }}>{part}</span>
      ) : (
        part
      )
    );
  };

  // pop up modal when a trending card is clicked 
  const [modal, setModal] = useState(false);
  const toggleModal = () => { setModal(!modal); };
  const handleCardClick = () => {
    toggleModal();
  };


  return (
    <>
      <div className="trending-card" onClick={handleCardClick}>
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
          {/* Display multiple categories */}
          <div className="categories">
            {category.map((cat, index) => (
              <button key={index} className="category">{cat}</button>
            ))}
          </div>
          {/* Display safety categories in red */}
          <div className="safety-categories">
            {safetyCategories.map((safetyCat, index) => (
              <button key={index} className="safety-category">{safetyCat}</button>
            ))}
          </div>
        </div>
      </div>
      {modal && (
        <div className='modal'>
          <div className="overlay"></div>
          <div className='modal-content'>
            <Popup title = {title} opportunity={opportunity} risk={risk} url={url} post_date ={post_date} ai_summary ={ai_summary}/>
            <button className="close-modal" onClick={toggleModal}>×</button>
          </div>
        </div>
      )}
    </>
  );
};

export default TrendingCard;
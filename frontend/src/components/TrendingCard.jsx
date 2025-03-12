import React, { useState } from 'react';
import '../styles/TrendingCard.css';
import '../styles/Modal.css';

const TrendingCard = ({ title, rating, opportunity, risk, searchTerm }) => {
    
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
    // remove the opportunity and risk and create post button, when clicked pull up new window ontop of screen holding the new display format
  // pop up modal when a trending card is clicked 
    const [modal, setModal] = useState(false);
    const toggleModal = () =>{ setModal(!modal)};
    const handleCardClick=()=>{
      toggleModal();
    }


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
        <div className="opportunity">
          <h4 style={{ color: 'green' }}>Opportunity:</h4>
          <p>{opportunity}</p>
        </div>
        <div className="risk">
          <h4 style={{ color: 'red' }}>Risk:</h4>
          <p>{risk}</p>
        </div>
      </div>
    </div>
    {modal&&(
      <div className='modal'>
      <div className= "overlay"></div>
      <div className='modal-content'>
        <h2>Trending card</h2>
        <button className='close-modal' onClick={toggleModal}>CLOSE</button>
      </div>
    </div>
    )}
    </>
  );
};

export default TrendingCard
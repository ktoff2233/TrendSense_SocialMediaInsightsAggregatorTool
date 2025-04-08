import React, { useState } from 'react';
import '../styles/TrendingCard.css';
import '../styles/Modal.css';
import Popup from './Popup';

//import {generateLinearEasing} from "framer-motion";
export const TrendingCard = ({ trend_id, trend_name, rating, opportunity, risk, searchTerm, sentiment, branding_strategy,categories, safety_categories = [], urls=[], created_at, summary}) => {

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
  const trendId = [trend_id]
  const toggleModal = () => { setModal(!modal); };
  const handleCardClick = () => {
    toggleModal();
  };


  return (
      <>
        <div className="trending-card" onClick={handleCardClick}>
          <div className="card-header">
            <span> {created_at} </span>
            <h3>{highlightSearchTerm(trend_name)}</h3>
            {/*<div className="rating">*/}
            {/*  {[...Array(5)].map((_, i) => (*/}
            {/*      <span key={i} className={i < rating ? 'star filled' : 'star'}>★</span>*/}
            {/*  ))}*/}
            {/*</div>*/}
          </div>

          <div className="card-content">
            {/* Display multiple categories */}
            <div className="categories">
              {categories.map((cat, index) => (
                  <button key={index} className="category">{cat}</button>
              ))}
            </div>
            {/* Display safety categories in red */}
            <div className="safety-categories">
              {safety_categories.map((safetyCat, index) => (
                  <button key={index} className="safety-category">{safetyCat}</button>
              ))}
            </div>

          </div>

        </div>


        {modal && (
            <div className='modal'>
              <div className="overlay"></div>
              <div className='modal-content'>

                <Popup
                    trend_id={trend_id}
                    trend_name={trend_name}
                    opportunity={opportunity}
                    risk={risk}
                    urls={urls}
                    created_at={created_at}
                    summary={summary}
                    sentiment={sentiment}
                    branding_strategy={branding_strategy}
                    trendId={trendId}
                    //general_impact={general_impact}
                />

                <button className="close-modal" onClick={toggleModal}>×</button>
              </div>
            </div>
        )}
      </>
  );
};

export default TrendingCard;
import '../styles/Graphs.css';
import React, { useState } from 'react';
import GraphPopup from './GraphPopup';


function Graphs({ labels = [] }) {
  const [modal, setModal] = useState(false);
  const toggleModal = () => { setModal(!modal); };
  const handleCardClick = () => {
    toggleModal();
  };


  return (
    <>
    <div className="graphs" onClick={handleCardClick}>
      {labels.map((label, index) => (
        <div key={index} className="graph-wrapper">
          <h4 className="graph-title">{label}</h4>
          <div className="graph">
          </div>
        </div>
      ))}
    </div>
    {modal && (
            <div className='modal'>
              <div className="overlay"></div>
              <div className='modal-content'>
                <GraphPopup></GraphPopup>
                <button className="close-modal" onClick={toggleModal}>×</button>
              </div>
            </div>
        )}
    </>
  );
}

export default Graphs;
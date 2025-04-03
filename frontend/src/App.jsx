import React, { useState } from 'react';
import Sidebar from './components/Sidebar';
import { Outlet, useLocation } from 'react-router-dom';

import './styles/Sidebar.css';
import './styles/Header.css';
import './styles/Dashboard.css';
import './styles/index.css';
import GraphPopup from './components/GraphPopup';
import Graph from "./images/Graph.png";
import Dashboard from './components/Dashboard';
import Header from './components/Header';
import Graphs from './components/Graphs';

function App() {
  const location = useLocation();
  return (
    <div className='app'>
      <Sidebar/>
        <main>
          {location.pathname ==="/"?(<>
            <Header/>
          {
          /*Edit here to add to the landing/home page */
          <>
          <div className="dashboard">
            <h1>Welcome to TrendSense</h1>
            </div>
            {/* pass label to create a graph space with the heading 
                create another prop for passing graph*/}
            <Graphs labels={['Categories', 'Safety Categories', 'Traffic', 'Media', 'Trending topics', 'new stuff','new things',]} />
              {/* <GraphPopup></GraphPopup> */}

            {/* <iframe
              src="https://chart-generator.draxlr.com/embed/kJPgZlMSvfQTvtZQBeTABIXplgWp14Qc"
              loading="lazy"
              title="Draxlr pie chart"
              frameBorder="0"
              allowFullScreen
              style={{
                position: "absolute",
                top: 0,
                left: 10,
                width: "80%",
                height: "70%",
              }}
            ></iframe> */}
            
        </>
          }
          </>)

          :(
          <Outlet/>
        )}
         {/* Manages searchTerm state, passing it to Dashboard and setSearchTerm to Header for updates */}
        </main>
    </div>
      )
}
export default App

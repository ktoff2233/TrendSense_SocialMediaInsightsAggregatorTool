import React from 'react';
import Sidebar from './components/Sidebar';
import { Outlet, useLocation } from 'react-router-dom';

import './styles/Sidebar.css';
import './styles/Header.css';
import './styles/Dashboard.css';
import './styles/index.css';
import './styles/LandingPage.css';
import Dashboard from './components/Dashboard';
import Header from './components/Header';
import Graphs from './components/Graphs';

function App() {
  const location = useLocation();

  return (
    <div className='app'>
      <Sidebar />
      <main>
        {location.pathname === "/" ? (
          <div className="landing-container">
            <section className="hero dark-green-bg">
              <h1 className="app-name">
                <span className="trend-white">Trend</span>
                <span className="sense-black">Sense</span>
              </h1>
              <p className="tagline">Make sense of the trends that shape the internet.</p>
            </section>

            <section className="features">
              <div className="feature-box">
                <h3>🌐 Real-Time Trend Aggregation</h3>
                <p>Pulls live data from Twitter, TikTok, and YouTube.</p>
              </div>
              <div className="feature-box">
                <h3>📊 Opportunity & Risk Insights</h3>
                <p>AI-powered analysis highlights trends to jump on—or avoid.</p>
              </div>
              <div className="feature-box">
                <h3>🧠 Actionable Recommendations</h3>
                <p>Not just info, but guidance for decision-making.</p>
              </div>
            </section>

            <section className="audience">
              <h2>Perfect for...</h2>
              <ul>
                <li>🎯 Marketing Teams</li>
                <li>🔍 Trend Analysts</li>
                <li>🚀 Startup Founders</li>
                <li>🧑‍💼 Agencies & Consultants</li>
              </ul>
            </section>
          </div>
        ) : (
          <Outlet />
        )}
      </main>
    </div>
  );
}

export default App;

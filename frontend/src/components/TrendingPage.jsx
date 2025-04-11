import React, { useState } from 'react';
import Header from './Header';
import Dashboard from './Dashboard';

import '../styles/Sidebar.css';
import '../styles/Header.css';
import '../styles/Dashboard.css';
import '../styles/index.css';

function TrendingPage() {
  const [searchTerm, setSearchTerm] = useState('');
  return (
    <div className='app'>
        <main>
         {/* Manages searchTerm state, passing it to Dashboard and setSearchTerm to Header for updates */}
          <Header setSearchTerm={setSearchTerm} />
          <Dashboard searchTerm={searchTerm} />
        </main>
    </div>
      )
}
export default TrendingPage;

import React, { useState } from 'react';
import Sidebar from './components/Sidebar';
import Header from './components/Header';
import Dashboard from './components/Dashboard';

import './styles/Sidebar.css';
import './styles/Header.css';
import './styles/Dashboard.css';
import './styles/index.css';

function App() {
  const [searchTerm, setSearchTerm] = useState('');

  return (
    <div className='app'>
      <Sidebar/>
        <main>
         {/* Manages searchTerm state, passing it to Dashboard and setSearchTerm to Header for updates */}
          <Header setSearchTerm={setSearchTerm} />
          <Dashboard searchTerm={searchTerm} />
        </main>
    </div>
      )
}
export default App

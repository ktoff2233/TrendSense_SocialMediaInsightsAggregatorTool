import React, { useState } from 'react';
import Sidebar from './components/Sidebar';
import { Outlet, useLocation } from 'react-router-dom';

import './styles/Sidebar.css';
import './styles/Header.css';
import './styles/Dashboard.css';
import './styles/index.css';
import Dashboard from './components/Dashboard';
import Header from './components/Header';

function App() {
  const location = useLocation();

  return (
    <div className='app'>
      <Sidebar/>
        <main>
          {location.pathname ==="/"?(<>
          {/*Edit here to add to the landing/home page */}
          <Header/>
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

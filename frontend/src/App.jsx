import React, { useState } from 'react';
import Sidebar from './components/Sidebar';
import { NavLink, Outlet } from 'react-router-dom';

import './styles/Sidebar.css';
import './styles/Header.css';
import './styles/Dashboard.css';
import './styles/index.css';

function App() {

  return (
    <div className='app'>
      <Sidebar/>
        <main>
          <Outlet/>
         {/* Manages searchTerm state, passing it to Dashboard and setSearchTerm to Header for updates */}
        </main>
    </div>
      )
}
export default App

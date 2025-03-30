import React, { useState } from 'react';
import Sidebar from './Sidebar';
import Header from './Header';
import Dashboard from './Dashboard';
import {useParams} from 'react-router-dom';

import '../styles/Sidebar.css';
import '../styles/Header.css';
import '../styles/Dashboard.css';
import '../styles/index.css';

function SocialMedia() {
    const [searchTerm, setSearchTerm] = useState('');
    const { socialMedia } = useParams();
    const [timePeriod, setTimePeriod] = useState("daily");
    const queryLimit = "50";
    const offset = "0";
  return (
    <div className='app'>
        <main>
         {/* Manages searchTerm state, passing it to Dashboard and setSearchTerm to Header for updates */}
          <Header setSearchTerm={setSearchTerm} />
            <Dashboard
                searchTerm={searchTerm}
                socialMedia={socialMedia}
                timePeriod={timePeriod}
                setTimePeriod={setTimePeriod}
                queryLimit={queryLimit}
                offset={offset}
            />
        </main>
    </div>
      )
}
export default SocialMedia;

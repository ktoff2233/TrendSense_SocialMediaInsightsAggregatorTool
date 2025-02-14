import React from 'react';
import { Home, ClockArrowUp, Twitter, Youtube, Instagram } from 'lucide-react';
import '../styles/Sidebar.css';

const Sidebar = ({ setCurrentPage }) => {
  // place each element on the side bar in the array
  const menuItems = [
    { title: 'Home', icon: Home, page: 'home' },
    { title: 'Tiktok', icon: ClockArrowUp, page: 'tiktok' },
    { title: 'Twitter', icon: Twitter, page: 'twitter' },
    { title: "Youtube", icon: Youtube, page: 'youtube'},
    { title: "Instagram", icon: Instagram, page: 'instagram'}
  ];

  return (
    <div className="sidebar">
      <div className="sidebar-header">
        <h1>Social Media Trend Aggregator</h1>
      </div>
      <div className="sidebar-content">
        <ul className="sidebar-menu">
          {menuItems.map((item) => (
            <li key={item.page} className="sidebar-menu-item">
              <button
                className="sidebar-menu-button" 
                onClick={() => setCurrentPage(item.page)} //when button clicked, return the page associated
              >
                <item.icon size={25} />
                {/* display the elements title and icon */}
                <span> {item.title}</span>
              </button>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
};

export default Sidebar;
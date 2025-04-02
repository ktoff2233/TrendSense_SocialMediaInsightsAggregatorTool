import React, { useState, useEffect, useRef } from 'react';
import { Search, Bell, Sliders } from 'lucide-react'
import '../styles/Header.css'
import userIcon from "../images/user.jpg"

const Header = ({ setSearchTerm, setFilterTopic }) => {
  const [isDropdownVisible, setIsDropdownVisible] = useState(false);
  const [selectedTopic, setSelectedTopic] = useState('All Topics');
  const dropdownRef = useRef(null);
  const filterBtnRef = useRef(null); 

  const [isNotificationVisible, setIsNotificationVisible] = useState(false); // State for notification dropdown
  const notificationRef = useRef(null);

  // Close dropdown if clicked outside
  useEffect(() => {
    const handleClickOutside = (event) => {
      if (dropdownRef.current && !dropdownRef.current.contains(event.target) && !filterBtnRef.current.contains(event.target)) {
        setIsDropdownVisible(false);
      }
      if (
        notificationRef.current &&
        !notificationRef.current.contains(event.target)
      ) {
        setIsNotificationVisible(false);
      }
    };
    document.addEventListener('mousedown', handleClickOutside);
    return () => {
      document.removeEventListener('mousedown', handleClickOutside);
    };
  }, []);

  const handleFilterToggle = () => {
    setIsDropdownVisible(!isDropdownVisible);
  };
  
  const handleNotificationToggle = () => {
    setIsNotificationVisible(!isNotificationVisible);
  };

  const handleTopicChange = (e) => {
    setSelectedTopic(e.target.value);
    setFilterTopic(e.target.value); 
    setIsDropdownVisible(false); 
  };

  return (
    <header className="header">
      <div className="search-bar">
        <Search /> {/* Search bar icon with input for search bar */}
        <input
          type="text"
          placeholder="Search..."
           /* Updates the searchTerm state with the user's input in lowercase */
          onChange={(e) => setSearchTerm(e.target.value.toLowerCase())}
        />
        <button
          ref={filterBtnRef}
          className="filter-btn"
          onClick={handleFilterToggle}
        >
          <Sliders /> {/* Filter icon */}
        </button>

        {/* Dropdown for filter options */}
        {isDropdownVisible && (
          <div ref={dropdownRef} className="filter-dropdown">
            <select value={selectedTopic} onChange={handleTopicChange}>
              <option value="">All Topics</option>
              <option value="Technology">Technology</option>
              <option value="Business">Business</option>
              <option value="Health">Health</option>
              <option value="Education">Education</option>
            </select>
          </div>
        )}
      </div>

      <div className="user-info">
        <button
          className={`notification-btn ${isNotificationVisible ? 'active' : ''}`}
          onClick={handleNotificationToggle}
          ref={notificationRef}
        >
          <Bell />
        </button>
        {isNotificationVisible && (
          <div className="notification-dropdown">
            <p>No new notifications for now</p>
          </div>
        )}

        <div className="avatar">{/* Avatar/User section  */}
          <img src={userIcon} alt="User Avatar" />
        </div>
        <div className="user-details">
          <span className="user-name">Group 20 </span>
          <span className="user-role">Admin</span>
        </div>
      </div>
    </header>
  )
}

export default Header
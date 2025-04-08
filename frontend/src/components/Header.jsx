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

  const [categories, setCategories] = useState([]); // Define categories state
  const [loading, setLoading] = useState(true); // State for loading
  const [error, setError] = useState(null); // State for errors
  
  
  useEffect(() => {
    const fetchCategories = async () => {
      setLoading(true);
      setError(null);
      try {
        const response = await fetch('http://localhost:8000/get_trend_by_categories?query_limit=10&time_period=daily'); // Replace with your API endpoint
        if (!response.ok) {
          const errorText = await response.text();
          throw new Error(`Failed to fetch categories: ${errorText}`);
        }
        const data = await response.json();

        // Extract unique categories
        const uniqueCategories = Array.from(
          new Set(
            data.flatMap((item) => item.categories.split(',')) // Split categories by comma and flatten the array
          )
        );

        setCategories(uniqueCategories); // Set unique categories
      } catch (error) {
        console.error('Error fetching categories:', error);
        setError(error.message);
      } finally {
        setLoading(false);
      }
    };

    fetchCategories();
  }, []);
  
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
            {loading ? (
              <p>Loading...</p>
            ) : error ? (
              <p>Error: {error}</p>
            ) : (
              <select value={selectedTopic} onChange={handleTopicChange}>
                <option value="">All Topics</option>
                {categories.map((category, index) => (
                  <option key={index} value={category}>
                    {category}
                  </option>
                ))}
              </select>
            )}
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
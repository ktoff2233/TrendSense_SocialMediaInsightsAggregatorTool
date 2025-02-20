import React, { useState } from 'react';
import { Search, Bell } from 'lucide-react'
import '../styles/Header.css'
import userIcon from "../images/user.jpg";

const Header = ({ setSearchTerm }) => {
  return (
    <header className="header">
      <div className="search-bar">
        <Search />{/* Search bar icon with input for search bar  */ }
        <input
          type="text"
          placeholder="Search..."
          /* Updates the searchTerm state with the user's input in lowercase */
          onChange={(e) => setSearchTerm(e.target.value.toLowerCase())}
        />
      </div>

      <div className="user-info">
        <button className="notification-btn">
          <Bell/>
        </button>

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
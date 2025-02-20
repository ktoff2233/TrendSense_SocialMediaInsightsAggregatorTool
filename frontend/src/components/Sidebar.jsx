import React from 'react'
import '../styles/Sidebar.css'
import logo from "../images/logo.png";
import { NavLink, Outlet } from 'react-router-dom';

const Sidebar = () => {
  const socialMedias = ['Twitter', 'Tiktok', 'Youtube', 'Instagram'];
  return (
    <aside className="sidebar">
      <div className="logo">
        <NavLink to='/'><img src={logo} alt="TrendSenseLogo" /></NavLink>
        {/*<span>Social Media Trend Aggregator</span>*/}
      </div>

      <nav>{/* side bar part with links */}
      <NavLink to='/Trending'>Overview</NavLink>
        <a href="#">Tasks</a>
        <a href="#">Team</a>
        <a href="#">Messages</a>
        <div className="trending-section">
          <span>Trending</span>
          {socialMedias.map(socialMedia =>(
            <NavLink key = {socialMedia} to={`/${socialMedia}`}>
              {socialMedia}
              </NavLink>
          ))
          }
        </div>
        {/* Add More*/}
      </nav>
    </aside>
  )
}

export default Sidebar
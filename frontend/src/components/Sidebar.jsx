import React from 'react'
import '../styles/Sidebar.css'
import logo from "../images/logo.png";
import { NavLink} from 'react-router-dom';
import twitterIcon from '../images/twitter-icon.png';
import tiktokIcon from '../images/tiktok-icon.png';
import youtubeIcon from '../images/youtube-icon.png';


const Sidebar = () => {

  const socialMedias = [
    { name: 'Twitter', icon: twitterIcon },
    { name: 'TikTok', icon: tiktokIcon },
    { name: 'YouTube', icon: youtubeIcon },
  ];

  return (
    <aside className="sidebar">
      {/* logo homepage button */}
      <div className="logo">
        <NavLink to='/'><img src={logo} alt="TrendSenseLogo" /></NavLink>
      </div>

      <nav>{/* side bar part with links */}
      <NavLink to='/Trending'>Overview</NavLink>
        <div className="trending-section">
          <span>Trending</span>
          {socialMedias.map(({ name, icon }) => (
            <NavLink key={name} to={`/${name}`} className="social-media-link">
              <img src={icon} alt={`${name} icon`} className="social-icon" /> {name}
              </NavLink>
          ))
          }
        </div>
        {/* Add More Sidebar buttons*/}
      </nav>
    </aside>
  )
}

export default Sidebar
import React from 'react'
import '../styles/Sidebar.css'
import logo from "../images/logo.png";
import { NavLink} from 'react-router-dom';
import twitterIcon from '../images/twitter-icon.png';
import tiktokIcon from '../images/tiktok-icon.png';
import youtubeIcon from '../images/youtube-icon.png';
import instagramIcon from '../images/instagram-icon.png';


const Sidebar = () => {
  const socialMedias = [
    { name: 'Twitter', icon: twitterIcon },
    { name: 'Tiktok', icon: tiktokIcon },
    { name: 'Youtube', icon: youtubeIcon },
    { name: 'Instagram', icon: instagramIcon }
  ];

  return (
    <aside className="sidebar">
      <div className="logo">
        <NavLink to='/'><img src={logo} alt="TrendSenseLogo" /></NavLink>
      </div>

      <nav>{/* side bar part with links */}
      <NavLink to='/Trending'>Overview</NavLink>
        <a href="#">Tasks</a>
        <a href="#">Team</a>
        <a href="#">Messages</a>
        <div className="trending-section">
          <span>Trending</span>
          {socialMedias.map(({ name, icon }) => (
            <NavLink key={name} to={`/${name}`} className="social-media-link">
              <img src={icon} alt={`${name} icon`} className="social-icon" /> {name}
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
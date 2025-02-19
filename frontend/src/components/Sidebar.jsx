import React from 'react'
import '../styles/Sidebar.css'

const Sidebar = () => {
  return (
    <aside className="sidebar">
      <div className="logo">
        <img src="/path-to-your-logo.png" alt="hi" />
        <span>Social Media Trend Aggregator</span>
      </div>

      <nav>{/* side bar part with links */}
        <a href="#" >Overview</a>
        <a href="#">Tasks</a>
        <a href="#">Team</a>
        <a href="#">Messages</a>
        <div className="trending-section">
          <span>Trending</span>
          <a href="#">Twitter</a>
          <a href="#">Tiktok</a>
          <a href="#">Youtube</a>
          <a href="#">Instagram</a>
        </div>
        {/* Add More*/}
      </nav>
    </aside>
  )
}

export default Sidebar
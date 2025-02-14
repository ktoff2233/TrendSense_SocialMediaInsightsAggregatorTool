import React, { useState } from 'react'
import Sidebar from './components/Sidebar'
import Home from './components/Home'
import Tiktok from './components/Tiktok'
import Twitter from './components/Twitter'
import Youtube from './components/Youtube'
import './styles/App.css'
import Instagram from './components/Instagram'


const App = () => {
  const [currentPage, setCurrentPage] = useState('home')

  const renderPage = () => {
    switch (currentPage) {
      case 'home':
        return <Home />
      case 'tiktok':
        return <Tiktok />
      case 'twitter':
        return <Twitter />
      case 'youtube':
        return <Youtube/>
      case 'instagram':
        return <Instagram/>
      default:
        return <Home />
    }
    
  }

  return (
    <div className="app-container">
      <Sidebar setCurrentPage={setCurrentPage} />
      <main className="main-content">
        {renderPage()}
      </main>
    </div>
  )
}

export default App
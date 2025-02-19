import React from 'react'
import Sidebar from './components/Sidebar'
import Header from './components/Header'
import Dashboard from './components/Dashboard'

import './styles/Sidebar.css'
import './styles/Header.css'
import './styles/Dashboard.css'
import './styles/index.css'

function App() {
  return (
    <div className='app'>
      <Sidebar/>
        <main>
          <Header/>
          <Dashboard/>
        </main>
    </div>
      )
}
export default App

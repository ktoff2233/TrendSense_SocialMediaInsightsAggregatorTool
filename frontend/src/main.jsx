import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { createBrowserRouter, RouterProvider } from 'react-router-dom';
import App from './App.jsx';
import TrendingPage from './components/TrendingPage.jsx'
import './styles/index.css';
import NotFoundPage from './components/NotFoundPage.jsx';
import SocialMedia from './components/SocialMedia.jsx';



// Define your routes (even if just for the main page for now)
const router = createBrowserRouter([
  {
    path: "/",
    element: <App />,
    errorElement: <NotFoundPage/>,
    children:[{
      path:"/Trending",
      element: <TrendingPage/>,
      children:[{
        path:"/Trending/:socialMedia",
        element: <SocialMedia/>,
    }]
  }]
  },
]);



createRoot(document.getElementById('root')).render(
  <StrictMode>
    <RouterProvider router={router} />
  </StrictMode>
);

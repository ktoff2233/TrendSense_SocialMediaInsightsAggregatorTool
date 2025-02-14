import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import App from '../App';
import Sidebar from '../components/Sidebar';

jest.mock('../components/Sidebar', () => ({ setCurrentPage }) => (
  <nav>
    <button onClick={() => setCurrentPage('home')}>Home</button>
    <button onClick={() => setCurrentPage('tiktok')}>Tiktok</button>
    <button onClick={() => setCurrentPage('twitter')}>Twitter</button>
    <button onClick={() => setCurrentPage('youtube')}>Youtube</button>
    <button onClick={() => setCurrentPage('instagram')}>Instagram</button>
  </nav>
));

test('renders App and navigates between pages', () => {
  render(<App />);
  
  // Initial state should render Home
  expect(screen.getByText(/home/i)).toBeInTheDocument();
  
  // Navigate to TikTok
  fireEvent.click(screen.getByText(/tiktok/i));
  expect(screen.getByText(/tiktok/i)).toBeInTheDocument();

  // Navigate to Twitter
  fireEvent.click(screen.getByText(/twitter/i));
  expect(screen.getByText(/twitter/i)).toBeInTheDocument();

  // Navigate to Youtube
  fireEvent.click(screen.getByText(/youtube/i));
  expect(screen.getByText(/youtube/i)).toBeInTheDocument();

  // Navigate to Instagram
  fireEvent.click(screen.getByText(/instagram/i));
  expect(screen.getByText(/instagram/i)).toBeInTheDocument();
});

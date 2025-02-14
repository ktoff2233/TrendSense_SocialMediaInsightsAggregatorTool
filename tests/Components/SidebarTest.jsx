import React from 'react';
import { render, fireEvent } from '@testing-library/react';
import Sidebar from './Sidebar';

describe('Sidebar component', () => {
  it('renders correctly and triggers setCurrentPage on menu item click', () => {
    // Mock the setCurrentPage function
    const setCurrentPageMock = jest.fn();

    // Render the Sidebar component
    const { getByText } = render(<Sidebar setCurrentPage={setCurrentPageMock} />);

    // Check if all menu items are rendered
    expect(getByText('Home')).toBeInTheDocument();
    expect(getByText('Tiktok')).toBeInTheDocument();
    expect(getByText('Twitter')).toBeInTheDocument();
    expect(getByText('Youtube')).toBeInTheDocument();
    expect(getByText('Instagram')).toBeInTheDocument();

    // Simulate a click on the "Home" button
    fireEvent.click(getByText('Home'));

    // Ensure the setCurrentPageMock is called with the correct argument ('home')
    expect(setCurrentPageMock).toHaveBeenCalledWith('home');

    // Simulate a click on the "Twitter" button
    fireEvent.click(getByText('Twitter'));

    // Ensure the setCurrentPageMock is called with the correct argument ('twitter')
    expect(setCurrentPageMock).toHaveBeenCalledWith('twitter');
  });
});

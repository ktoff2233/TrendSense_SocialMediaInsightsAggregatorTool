import React from 'react';
import { render } from '@testing-library/react';
import Twitter from './Twitter';

describe('Twitter component', () => {
  it('renders the correct content', () => {
    // Render the Twitter component
    const { getByText } = render(<Twitter />);

    // Check if the heading and paragraph are rendered with the correct text
    expect(getByText('Analyse Main Trends From X (formerly twitter)')).toBeInTheDocument();
    expect(getByText('Relevant trend data')).toBeInTheDocument();
  });
});

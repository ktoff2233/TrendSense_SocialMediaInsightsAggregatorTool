import React from 'react';
import { render } from '@testing-library/react';
import Tiktok from './Tiktok';

describe('Tiktok component', () => {
  it('renders the correct content', () => {
    // Render the Tiktok component
    const { getByText } = render(<Tiktok />);

    // Check if the heading and paragraph are rendered with the correct text
    expect(getByText('Analyse Trends From Tiktok')).toBeInTheDocument();
    expect(getByText('Trend data')).toBeInTheDocument();
  });
});

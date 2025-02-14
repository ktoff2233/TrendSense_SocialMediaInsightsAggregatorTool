import React from 'react';
import { render } from '@testing-library/react';
import Youtube from './Youtube';

describe('Youtube component', () => {
  it('renders the correct content', () => {
    // Render the Youtube component
    const { getByText } = render(<Youtube />);

    // Check if the heading and paragraph are rendered with the correct text
    expect(getByText('Trending Content on Youtube')).toBeInTheDocument();
    expect(getByText('Data')).toBeInTheDocument();
  });
});

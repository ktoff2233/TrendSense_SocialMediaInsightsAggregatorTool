import { render, screen } from '@testing-library/react';
import Home from '../components/Home';

test('renders Home component with heading and paragraph', () => {
  render(<Home />);
  
  // Check if heading is present
  expect(screen.getByRole('heading', { level: 2 })).toHaveTextContent('Welcome to the Home Page');
  
  // Check if paragraph is present
  expect(screen.getByText('Insert Data Here')).toBeInTheDocument();
});

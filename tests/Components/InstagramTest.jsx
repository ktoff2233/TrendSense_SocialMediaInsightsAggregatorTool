import { render, screen } from '@testing-library/react';
import Instagram from '../components/Instagram';

test('renders Instagram component with heading and paragraph', () => {
  render(<Instagram />);
  
  // Check if heading is present
  expect(screen.getByRole('heading', { level: 2 })).toHaveTextContent('Instagram');
  
  // Check if paragraph is present
  expect(screen.getByText('This is the main content of the home page.')).toBeInTheDocument();
});
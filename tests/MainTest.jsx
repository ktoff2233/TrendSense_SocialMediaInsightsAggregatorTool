import React from 'react';
import { render, screen } from '@testing-library/react';
import Main from '../Main';
import App from '../App';

jest.mock('../App', () => () => <div>Mocked App</div>);

test('renders Main and includes App component', () => {
  render(<Main />);
  
  // Check if the mocked App component is rendered
  expect(screen.getByText(/mocked app/i)).toBeInTheDocument();
});

import { Link } from "react-router-dom";

const NotFoundPage = () => {
  return (
    <div style={{ fontSize: '44px', textAlign: 'center' }}>
      404 Not Found
      <div>
        <Link to="/" style={{ color: 'black', textDecoration: 'none' }}>
          Go back to Home
        </Link>
      </div>
    </div>
  );
}

export default NotFoundPage;


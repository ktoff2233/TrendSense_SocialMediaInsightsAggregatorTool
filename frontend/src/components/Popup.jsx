import '../styles/TrendingCard.css';
import '../styles/Modal.css';
function Popup({title, opportunity, risk, url, post_date}){
  return (
    <>
            <h2>{title}</h2> 
            <p>Link: <a href="">{url}</a><br/> Date: {post_date}</p>
            <h4>Description:</h4>
            <p>trend summary....</p>
            <div className="opportunity">
              <h4 style={{ color: 'green' }}>Opportunity:</h4>
              <p>{opportunity}</p>
              <div className="risk">
                <h4 style={{ color: 'red' }}>Risk:</h4>
                <p>{risk}</p>
              </div>
            </div>
        </>
        );
}
export default Popup;

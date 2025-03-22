import '../styles/TrendingCard.css';
import '../styles/Modal.css';
function Popup({title, opportunity, risk, url, post_date,ai_summary}){
  return (
    <>
            <h2>{title}</h2> 
            <h4>{ai_summary}</h4>
            <p>Link: <a href={url}>{url}</a><br/> Date: {post_date}</p>
            <div className="opportunity">
              <h4 style={{ color: 'green', fontSize:"1.2em" }}>Opportunity:</h4>
              <p style={{fontSize:"1.2em"}}>{opportunity}</p>
              <div className="risk">
                <h4 style={{ color: 'red', fontSize:"1.2em" }}>Risk:</h4>
                <p style={{fontSize:"1.2em"}}>{risk}</p>
              </div>
            </div>
        </>
        );
}
export default Popup;

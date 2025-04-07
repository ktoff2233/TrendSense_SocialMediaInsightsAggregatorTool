    import '../styles/TrendingCard.css';
    import '../styles/Modal.css';
    import ReactMarkdown from 'react-markdown'
    function Popup({ trend_name, opportunity, risk, urls = [], created_at, summary, branding_strategy, sentiment, trendId }) {
        return (
            <>
                <h2>{trend_name}</h2>
                <p><strong>Analysis Date:</strong> {created_at}</p>
                <h4>Trend Summary: </h4>
                <p>{summary}</p>

                {/* Opportunity Section */}
                <div className="opportunity">
                    <h4 style={{color: 'green', fontSize: "1.2em"}}>Opportunity:</h4>
                    <ReactMarkdown style={{fontSize: "1.2em"}}>{opportunity}</ReactMarkdown>
                </div>

                {/* Risk Section */}
                <div className="risk">
                    <h4 style={{color: 'red', fontSize: "1.2em"}}>Risk:</h4>
                    <ReactMarkdown style={{fontSize: "1.2em"}}>{risk}</ReactMarkdown>
                </div>

                {/* Sentiment Section */}
                <div className="sentiment">
                    <h4 style={{fontSize: "1.2em"}}>Sentiment:</h4>
                    <ReactMarkdown style={{fontSize: "1.2em"}}>{sentiment}</ReactMarkdown>
                </div>

                {/* Branding Strategy Section */}
                <div className="branding-strategy">
                    <h4 style={{fontSize: "1.2em"}}>Branding Strategy:</h4>
                    <ReactMarkdown style={{fontSize: "1.2em"}}>{branding_strategy}</ReactMarkdown>
                </div>
                {/* Branding Strategy Section */}
                {/*<div className="general-impact">*/}
                {/*    <h4 style={{fontSize: "1.2em"}}>General Impact:</h4>*/}
                {/*    <p style={{fontSize: "1.2em"}}>{general_impact}</p>*/}
                {/*</div>*/}
                {/* Display multiple URLs properly */}
                <div className="links">
                    {urls.length > 0 ? (
                        <>
                            <p><strong>{urls.length > 1 ? "Links" : "Link"}:</strong></p>
                            {urls.map((url, index) => (
                                <p key={index}>
                                    <a href={url} target="_blank" rel="noopener noreferrer" className="popup-link">
                                        {url}
                                    </a>
                                </p>
                            ))}
                        </>
                    ) : (
                        <p>No links available</p>
                    )}
                </div>

            </>
        );
    }

    export default Popup;

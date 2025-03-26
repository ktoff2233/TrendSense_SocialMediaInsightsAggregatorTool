import React, { useState, useEffect, useRef } from 'react';
import TrendingCard from './TrendingCard';
import '../styles/Dashboard.css';
import { useParams } from 'react-router-dom';
import StatCard from './StatCard';

const Dashboard = ({ searchTerm, socialMedia }) => {

  const chatWrapperRef = useRef(null);
  const handleMouseDown = (e, direction) => {
  const wrapper = chatWrapperRef.current;
  const startX = e.clientX;
  const startY = e.clientY;
  const startWidth = wrapper.offsetWidth;
  const startHeight = wrapper.offsetHeight;
  const startTop = wrapper.offsetTop;
  const startLeft = wrapper.offsetLeft;

  const onMouseMove = (e) => {
    const dx = e.clientX - startX;
    const dy = e.clientY - startY;

    if (direction === 'bottom-right') {
      wrapper.style.width = `${startWidth + dx}px`;
      wrapper.style.height = `${startHeight + dy}px`;
    } else if (direction === 'bottom-left') {
      wrapper.style.width = `${startWidth - dx}px`;
      wrapper.style.height = `${startHeight + dy}px`;
      wrapper.style.left = `${startLeft + dx}px`;
    } else if (direction === 'top-right') {
      wrapper.style.width = `${startWidth + dx}px`;
      wrapper.style.height = `${startHeight - dy}px`;
      wrapper.style.top = `${startTop + dy}px`;
    } else if (direction === 'top-left') {
      wrapper.style.width = `${startWidth - dx}px`;
      wrapper.style.height = `${startHeight - dy}px`;
      wrapper.style.top = `${startTop + dy}px`;
      wrapper.style.left = `${startLeft + dx}px`;
    }
  };
  const onMouseUp= () =>{
    window.removeEventListener('mousemove', onMouseMove);
    window.removeEventListener('mouseup', onMouseUp);
  };
  window.addEventListener('mousemove', onMouseMove);
  window.addEventListener('mouseup', onMouseUp);
};

// state tracking for chatbox
  const [openChat,setOpenChat] = useState(false);
  const [chatInput, setChatInput] = useState('');
  const [chatMessages, setChatMessages] = useState([]);

  const handleSendMessage = () => {
    if (chatInput.trim() === '') return;

    setChatMessages(prev => [...prev, { sender: 'user', text: chatInput }]);
    setChatInput(''); // clear input

    // Simulate AI response (Replace with an API call)
    setTimeout(() => {
      setChatMessages(prev => [...prev, { sender: 'ai', text: "Thanks for your message!" }]);
    }, 500);
  };

// clear inputs
  const clearChat = () => {
    setChatMessages([]);
  };

  let overview = [
    {
      "trend_id": "t001",
      "trend_name": "Emergency Contact Videos",
      "urls": ["https://socialmedia.com/post/12345","https://socialmedia.com/post/12345","https://socialmedia.com/post/12345","https://socialmedia.com/post/12345"],
      "searchTerm": "emergency contact trend",
      "sentiment": "positive",
      "rating": 4,
      "opportunity": "Brands can engage by encouraging users to share humorous 'emergency contact' videos featuring their products, fostering organic promotion.",
      "risk": "Misinterpretation of the trend could lead to insensitivity, especially in serious contexts.",
      "categories": ["Viral Trends"],
      "safety_categories": ["Privacy Concerns", "Misinterpretation"],
      "created_at": "2025-03-10",
      "summary": "Users are humorously creating videos showcasing their emergency contacts' reactions to serious situations."
    },
    {
      "trend_id": "t002",
      "trend_name": "Nonchalant Elevator Entrances",
      "urls": ["https://fashiontrends.com/elevator-entrance"],
      "searchTerm": "cool elevator entrances trend",
      "sentiment": "positive",
      "rating": 3,
      "opportunity": "Fashion brands can showcase apparel through smooth, stylish elevator entrances, aligning with the trend's cool aesthetic.",
      "risk": "Overuse may render the content monotonous, reducing audience engagement.",
      "categories": ["Fashion & Lifestyle"],
      "safety_categories": [],
      "created_at": "2025-03-11",
      "summary": "A trend where users showcase stylish, effortless exits from elevators, often in fashionable outfits."
    },
    {
      "trend_id": "t003",
      "trend_name": "Phone-Free February",
      "urls": ["https://digitaldetox.com/phonefreefeb"],
      "searchTerm": "digital detox February",
      "sentiment": "positive",
      "rating": 5,
      "opportunity": "Wellness brands can promote digital detox products and experiences, aligning with the movement towards reduced screen time.",
      "risk": "Brands heavily reliant on digital engagement may see decreased interaction during this period.",
      "categories": ["Health & Wellness"],
      "safety_categories": ["Digital Well-being", "Social Isolation"],
      "created_at": "2025-02-28",
      "summary": "A movement encouraging users to take a break from phones and social media for mental well-being."
    },
    {
      "trend_id": "t004",
      "trend_name": "AI-Powered Content Creation",
      "urls": ["https://technews.com/ai-content"],
      "searchTerm": "AI-generated content trend",
      "sentiment": "neutral",
      "rating": 5,
      "opportunity": "Advertising firms can utilize AI to generate personalized content at scale, enhancing campaign efficiency and relevance.",
      "risk": "Overreliance on AI may lead to a lack of human touch, potentially alienating audiences seeking authenticity.",
      "categories": ["Technology & AI"],
      "safety_categories": ["Misinformation", "Privacy Concerns", "Job Displacement"],
      "created_at": "2025-03-08",
      "summary": "AI is being increasingly used to automate and personalize content creation for marketing and social media."
    },
    {
      "trend_id": "t005",
      "trend_name": "Social Commerce Expansion",
      "urls": ["https://ecommercetrends.com/social-shopping"],
      "searchTerm": "social media shopping trend",
      "sentiment": "positive",
      "rating": 5,
      "opportunity": "Brands can leverage in-app shopping features on platforms like TikTok and Instagram to streamline purchases and boost sales.",
      "risk": "Consumer skepticism towards in-app purchases due to privacy concerns may hinder adoption.",
      "categories": ["E-commerce & Retail"],
      "safety_categories": ["Consumer Protection", "Fraud Risk", "Privacy Concerns"],
      "created_at": "2025-03-07",
      "summary": "Social media platforms are integrating more in-app shopping features, making purchases seamless."
    },
    {
      "trend_id": "t006",
      "trend_name": "Micro-Influencer Partnerships",
      "urls": ["https://influencermarketing.com/micro-trend"],
      "searchTerm": "micro-influencers brand collaboration",
      "sentiment": "positive",
      "rating": 4,
      "opportunity": "Collaborating with micro-influencers allows brands to reach niche audiences with higher engagement rates at a lower cost.",
      "risk": "Ensuring brand alignment and managing numerous partnerships can be resource-intensive.",
      "categories": ["Influencer Marketing"],
      "safety_categories": [],
      "created_at": "2025-03-06",
      "summary": "Companies are partnering with niche influencers who have smaller but highly engaged audiences."
    },
    {
      "trend_id": "t007",
      "trend_name": "Short-Form Video Dominance",
      "urls": ["https://contenttrends.com/short-video"],
      "searchTerm": "TikTok short video trend",
      "sentiment": "positive",
      "rating": 5,
      "opportunity": "Brands can create engaging, bite-sized content for platforms like TikTok and Instagram Reels to capture audience attention quickly.",
      "risk": "The fast-paced nature of short-form content may lead to rapid content fatigue among audiences.",
      "categories": ["Social Media Trends"],
      "safety_categories": [],
      "created_at": "2025-03-05",
      "summary": "Short-form videos continue to dominate online content, especially on platforms like TikTok and Instagram Reels."
    },
    {
      "trend_id": "t008",
      "trend_name": "Sustainability and Social Responsibility",
      "urls": ["https://greenmarketing.com/sustainable-trends"],
      "searchTerm": "sustainable brand initiatives",
      "sentiment": "positive",
      "rating": 4,
      "opportunity": "Brands showcasing genuine eco-friendly practices can attract environmentally conscious consumers.",
      "risk": "Superficial or misleading claims (greenwashing) can lead to public backlash and damage credibility.",
      "categories": ["Sustainability & Ethics"],
      "safety_categories": [],
      "created_at": "2025-03-04",
      "summary": "Brands emphasizing sustainability and corporate social responsibility are gaining consumer trust."
    }
  ];

  let twitterTrends = overview;
  let tiktokTrends = overview;
  let youtubeTrends = [];
  let instagramTrends = overview;
  //
  // let trends = twitterTrends;
  // switch(socialMedia){
  //   case "Twitter":
  //     trends = twitterTrends;
  //     break;
  //   case "Youtube":
  //     trends = youtubeTrends;
  //     break;
  //   case "Instagram":
  //     trends = instagramTrends;
  //     break;
  //   case "Tiktok":
  //     trends = tiktokTrends;
  //     break;
  //   default:
  //     trends = overview;
  //     break;
  // }

  // Fetches trending data from the backend and stores it in the trends state
   const [trends, setTrends] = useState([]);
   useEffect(() => {
     const fetchTrends = async () => {
       try {
         //console.log("fetching trends");
         const response = await fetch('http://localhost:8000/get_trends/?platform=twitter');
         const data = await response.json();
         //console.log("data", data);
         //console.log("data twitter", data.twitter);
         setTrends(data || []);
         console.log("trends", trends)
       } catch (error) {
         console.error('Error fetching trends:', error);
       }
     };
     fetchTrends();
   }, []);

  /* Filters the trends array to include only trends whose title contains the search term */
  const filteredTrends = trends.filter(trend =>
      trend.trend_name.toLowerCase().includes(searchTerm.toLowerCase())  // Use trend_name instead of title
  );

  return (
      <div className="dashboard">
        {socialMedia == null ? (<h1>Hi Group 20!</h1>) : (<h1>{socialMedia}</h1>)}

        <div className="trending-posts">
          <h2>Trending Posts</h2>
          <select>
            <option>Daily</option>
            <option>Monthly</option>
            <option>Yearly</option>
          </select>
        </div>
        <div className="stats">
          <StatCard title="Views" value={150000} change={28000}></StatCard>
          <StatCard title="Likes" value={12445} change={1020}></StatCard>
          <StatCard title="Clicks" value={1800} change={100}></StatCard>
        </div>
        <div className="trending-cards">
          {filteredTrends.map((trend, index) => (
              <TrendingCard
                  key={trend.trend_id}
                  trend_id={trend.trend_id}  // Pass trend_id as trend_id
                  trend_name={trend.trend_name}  // Pass trend_name as trend_name
                  rating={trend.rating}  // Pass rating
                  opportunity={trend.opportunity}  // Pass opportunity
                  risk={trend.risk}  // Pass risk
                  sentiment={trend.sentiment}  // Pass sentiment
                  branding_strategy={trend.branding_strategy || ''}  // Pass branding strategy
                  categories={trend.categories}  // Directly pass categories (array)
                  safety_categories={trend.safety_categories || []}  // Directly pass safety_categories (array)
                  urls={trend.urls}  // Pass URLs
                  created_at={trend.created_at}  // Pass created_at
                  summary={trend.summary}  // Pass summary
                  searchTerm={searchTerm}  // Pass searchTerm for highlighting
              />
          ))}
        </div>

        {/* Assistant Button */}
        <div className='assistant-box' onClick={() => setOpenChat(prev => !prev)}>
          <p className="assistant-text">
            {openChat ? 'X' : 'TS'}
          </p>
        </div>

        {openChat && (
          <div className='chat-wrapper' ref={chatWrapperRef}>
            <div className='resize-handle top-left' onMouseDown={(e) => handleMouseDown(e, 'top-left')}/>
            <div className="resize-handle top-right" onMouseDown={(e) => handleMouseDown(e, 'top-right')}/>
            <div className="resize-handle bottom-left" onMouseDown={(e) => handleMouseDown(e, 'bottom-left')}/>
            <div className="resize-handle bottom-right" onMouseDown={(e) => handleMouseDown(e, 'bottom-right')}/>
            
            <div className="chat-box">
              <div className="chat-header">AI Assistant
                <button className="clear-btn" onClick={clearChat}>Clear</button>
              </div>
              <div className="chat-body">
                {chatMessages.map((msg, index) => (
                    <p key={index} className={msg.sender === 'user' ? 'user-msg' : 'ai-msg'}>
                      {msg.text}
                    </p>
                ))}
              </div>
              <div className="chat-input-area">
                <input
                    type="text"
                    value={chatInput}
                    onChange={(e) => setChatInput(e.target.value)}
                    onKeyDown={(e) => {
                      if (e.key === 'Enter') {
                        e.preventDefault(); // prevents line breaks or form submission
                        handleSendMessage();
                      }
                    }}
                    placeholder="Type a message..."
                />
                <button onClick={handleSendMessage}>Send</button>
              </div>
            </div>
          </div>
        )}
      </div>
  );
};

export default Dashboard;

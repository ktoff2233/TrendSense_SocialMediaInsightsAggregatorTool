import React, { useState, useEffect } from 'react';
import TrendingCard from './TrendingCard';
import '../styles/Dashboard.css';
import { useParams } from 'react-router-dom';

import StatCard from './StatCard';

const Dashboard = ({ searchTerm, socialMedia }) => {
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
      "trendId": "t001",
      "trend": "Emergency Contact Videos",
      "url": "https://socialmedia.com/post/12345",
      "query": "emergency contact trend",
      "tweetId": "t123456789",
      "userId": "user56789",
      "title": "Emergency Contact Videos",
      "post_date": "2025-03-10",
      "full_text": "Everyone’s making emergency contact videos! 😂 If I get kidnapped, my best friend is my emergency contact, and she’ll just send memes back!",
      "ai_summary": "Users are humorously creating videos showcasing their emergency contacts' reactions to serious situations.",
      "sentiment": "positive",
      "rating": 4,
      "opportunity": "Brands can engage by encouraging users to share humorous 'emergency contact' videos featuring their products, fostering organic promotion.",
      "risk": "Misinterpretation of the trend could lead to insensitivity, especially in serious contexts.",
      "category": "Viral Trends",
      "safetyCategories": ["Privacy Concerns", "Misinterpretation"]
    },
    {
      "trendId": "t002",
      "trend": "Nonchalant Elevator Entrances",
      "url": "https://fashiontrends.com/elevator-entrance",
      "query": "cool elevator entrances trend",
      "tweetId": "t987654321",
      "userId": "user12345",
      "title": "Nonchalant Elevator Entrances",
      "post_date": "2025-03-11",
      "full_text": "The way people casually walk out of elevators in these videos is so smooth, I need to master this. 😎",
      "ai_summary": "A trend where users showcase stylish, effortless exits from elevators, often in fashionable outfits.",
      "sentiment": "positive",
      "rating": 3,
      "opportunity": "Fashion brands can showcase apparel through smooth, stylish elevator entrances, aligning with the trend's cool aesthetic.",
      "risk": "Overuse may render the content monotonous, reducing audience engagement.",
      "category": "Fashion & Lifestyle"
    },
    {
      "trendId": "t003",
      "trend": "Phone-Free February",
      "url": "https://digitaldetox.com/phonefreefeb",
      "query": "digital detox February",
      "tweetId": "t543219876",
      "userId": "user67890",
      "title": "Phone-Free February",
      "post_date": "2025-02-28",
      "full_text": "I survived #PhoneFreeFebruary! Feels weird being back online, but I actually loved the break. Highly recommend.",
      "ai_summary": "A movement encouraging users to take a break from phones and social media for mental well-being.",
      "sentiment": "positive",
      "rating": 5,
      "opportunity": "Wellness brands can promote digital detox products and experiences, aligning with the movement towards reduced screen time.",
      "risk": "Brands heavily reliant on digital engagement may see decreased interaction during this period.",
      "category": "Health & Wellness",
      "safetyCategories": ["Digital Well-being", "Social Isolation"]
    },
    {
      "trendId": "t004",
      "trend": "AI-Powered Content Creation",
      "url": "https://technews.com/ai-content",
      "query": "AI-generated content trend",
      "tweetId": "t765432198",
      "userId": "user99887",
      "title": "AI-Powered Content Creation",
      "post_date": "2025-03-08",
      "full_text": "AI is taking over content creation! 🤖 The ads I see are so personalized now, it's almost creepy.",
      "ai_summary": "AI is being increasingly used to automate and personalize content creation for marketing and social media.",
      "sentiment": "neutral",
      "rating": 5,
      "opportunity": "Advertising firms can utilize AI to generate personalized content at scale, enhancing campaign efficiency and relevance.",
      "risk": "Overreliance on AI may lead to a lack of human touch, potentially alienating audiences seeking authenticity.",
      "category": "Technology & AI",
      "safetyCategories": ["Misinformation", "Privacy Concerns", "Job Displacement"]
    },
    {
      "trendId": "t005",
      "trend": "Social Commerce Expansion",
      "url": "https://ecommercetrends.com/social-shopping",
      "query": "social media shopping trend",
      "tweetId": "t456789012",
      "userId": "user33445",
      "title": "Social Commerce Expansion",
      "post_date": "2025-03-07",
      "full_text": "I just bought an outfit straight from TikTok—this is too easy! 😂🛍️",
      "ai_summary": "Social media platforms are integrating more in-app shopping features, making purchases seamless.",
      "sentiment": "positive",
      "rating": 5,
      "opportunity": "Brands can leverage in-app shopping features on platforms like TikTok and Instagram to streamline purchases and boost sales.",
      "risk": "Consumer skepticism towards in-app purchases due to privacy concerns may hinder adoption.",
      "category": "E-commerce & Retail",
      "safetyCategories": ["Consumer Protection", "Fraud Risk", "Privacy Concerns"]
    },
    {
      "trendId": "t006",
      "trend": "Micro-Influencer Partnerships",
      "url": "https://influencermarketing.com/micro-trend",
      "query": "micro-influencers brand collaboration",
      "tweetId": "t345678901",
      "userId": "user77788",
      "title": "Micro-Influencer Partnerships",
      "post_date": "2025-03-06",
      "full_text": "More brands are working with smaller influencers now, and honestly, their recommendations feel way more real.",
      "ai_summary": "Companies are partnering with niche influencers who have smaller but highly engaged audiences.",
      "sentiment": "positive",
      "rating": 4,
      "opportunity": "Collaborating with micro-influencers allows brands to reach niche audiences with higher engagement rates at a lower cost.",
      "risk": "Ensuring brand alignment and managing numerous partnerships can be resource-intensive.",
      "category": "Influencer Marketing"
    },
    {
      "trendId": "t007",
      "trend": "Short-Form Video Dominance",
      "url": "https://contenttrends.com/short-video",
      "query": "TikTok short video trend",
      "tweetId": "t987654789",
      "userId": "user55667",
      "title": "Short-Form Video Dominance",
      "post_date": "2025-03-05",
      "full_text": "I feel like I only watch short videos now—YouTube who? 😂",
      "ai_summary": "Short-form videos continue to dominate online content, especially on platforms like TikTok and Instagram Reels.",
      "sentiment": "positive",
      "rating": 5,
      "opportunity": "Brands can create engaging, bite-sized content for platforms like TikTok and Instagram Reels to capture audience attention quickly.",
      "risk": "The fast-paced nature of short-form content may lead to rapid content fatigue among audiences.",
      "category": "Social Media Trends"
    },
    {
      "trendId": "t008",
      "trend": "Sustainability and Social Responsibility",
      "url": "https://greenmarketing.com/sustainable-trends",
      "query": "sustainable brand initiatives",
      "tweetId": "t112233445",
      "userId": "user99876",
      "title": "Sustainability and Social Responsibility",
      "post_date": "2025-03-04",
      "full_text": "Just found a clothing brand that’s actually sustainable—finally, no greenwashing! 🌿",
      "ai_summary": "Brands emphasizing sustainability and corporate social responsibility are gaining consumer trust.",
      "sentiment": "positive",
      "rating": 4,
      "opportunity": "Brands showcasing genuine eco-friendly practices can attract environmentally conscious consumers.",
      "risk": "Superficial or misleading claims (greenwashing) can lead to public backlash and damage credibility.",
      "category": "Sustainability & Ethics"
    }
];
  let twitterTrends = overview;
  let tiktokTrends = overview;
  let youtubeTrends = [];
  let instagramTrends = overview;

let trends = twitterTrends;
switch(socialMedia){
  case "Twitter":
    trends = twitterTrends;
    break;
  case "Youtube":
    trends = youtubeTrends;
    break;
  case "Instagram":
    trends = instagramTrends;
    break;
  case "Tiktok":
    trends = tiktokTrends;
    break;
  default:
    trends = overview;
    break;
}

  //  Fetches trending data from the backend and stores it in the trends state 
  //  const [trends, setTrends] = useState([]);
  //  useEffect(() => {
  //    const fetchTrends = async () => {
  //      try {
  //        console.log("fetching trends");
  //        const response = await fetch('http://localhost:8000/get_trends/?platform=twitter');
  //        const data = await response.json();
  //        console.log("data", data);
  //        console.log("data twitter", data.twitter);
  //        setTrends(data || []);
  //        console.log("trends", trends)
  //      } catch (error) {
  //        console.error('Error fetching trends:', error);
  //      }
  //    };
  //    fetchTrends();
  //  }, []);

  /* Filters the trends array to include only trends whose title contains the search term */
  const filteredTrends = trends.filter(trend =>
     trend.title.toLowerCase().includes(searchTerm.toLowerCase())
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
        <StatCard title = "Views" value={150000} change={28000}></StatCard>
        <StatCard title = "Likes" value={12445} change={1020}></StatCard>
        <StatCard title = "Clicks" value={1800} change={100}></StatCard>
      </div>
      <div className="trending-cards">
        {filteredTrends.map((trend, index) => (
          <TrendingCard key={index} {...trend} 
          searchTerm={searchTerm}
          category={trend.category.split(',')} // Split categories into an array
          safetyCategories={trend.safetyCategories || []} // Pass safety categories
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
  )}
    </div>
  );
};

export default Dashboard;
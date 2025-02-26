import React from 'react';
import TrendingCard from './TrendingCard';
import '../styles/Dashboard.css';
import { useParams } from 'react-router-dom';

function StatCard({ title, value, change }) {
  const growth = value !== 0 ? ((change / value) * 100).toFixed(2) : 0;
  const growthSymbol = change >= 0 ? "↑" : "↓";

  return (
    <div className="stat-card">
      <span>{title}</span>
      <h3>{value.toLocaleString()}</h3>
      <span className="growth">
        {change.toLocaleString()} {growthSymbol} {Math.abs(growth)}%
      </span>
    </div>
  );
}


const Dashboard = ({ searchTerm, socialMedia }) => {
  let trends = [];
  let overview = [
    {
      "title": "Emergency Contact Videos",
      "rating": 4,
      "opportunity": "Brands can engage by encouraging users to share humorous 'emergency contact' videos featuring their products, fostering organic promotion.",
      "risk": "Misinterpretation of the trend could lead to insensitivity, especially in serious contexts."
    },
    {
      "title": "Nonchalant Elevator Entrances",
      "rating": 3,
      "opportunity": "Fashion brands can showcase apparel through smooth, stylish elevator entrances, aligning with the trend's cool aesthetic.",
      "risk": "Overuse may render the content monotonous, reducing audience engagement."
    },
    {
      "title": "Phone-Free February",
      "rating": 5,
      "opportunity": "Wellness brands can promote digital detox products and experiences, aligning with the movement towards reduced screen time.",
      "risk": "Brands heavily reliant on digital engagement may see decreased interaction during this period."
    },
    {
      "title": "AI-Powered Content Creation",
      "rating": 5,
      "opportunity": "Advertising firms can utilize AI to generate personalized content at scale, enhancing campaign efficiency and relevance.",
      "risk": "Overreliance on AI may lead to a lack of human touch, potentially alienating audiences seeking authenticity."
    },
    {
      "title": "Social Commerce Expansion",
      "rating": 5,
      "opportunity": "Brands can leverage in-app shopping features on platforms like TikTok and Instagram to streamline purchases and boost sales.",
      "risk": "Consumer skepticism towards in-app purchases due to privacy concerns may hinder adoption."
    },
    {
      "title": "Micro-Influencer Partnerships",
      "rating": 4,
      "opportunity": "Collaborating with micro-influencers allows brands to reach niche audiences with higher engagement rates at a lower cost.",
      "risk": "Ensuring brand alignment and managing numerous partnerships can be resource-intensive."
    },
    {
      "title": "Short-Form Video Dominance",
      "rating": 5,
      "opportunity": "Brands can create engaging, bite-sized content for platforms like TikTok and Instagram Reels to capture audience attention quickly.",
      "risk": "The fast-paced nature of short-form content may lead to rapid content fatigue among audiences."
    },
    {
      "title": "Sustainability and Social Responsibility",
      "rating": 4,
      "opportunity": "Brands showcasing genuine eco-friendly practices can attract environmentally conscious consumers.",
      "risk": "Superficial or misleading claims (greenwashing) can lead to public backlash and damage credibility."
    },
    {
      "title": "Live Social Media Shopping",
      "rating": 4,
      "opportunity": "Real-time product demonstrations can drive immediate purchases and enhance customer engagement.",
      "risk": "Technical issues during live sessions can negatively impact user experience and brand perception."
    },
    {
      "title": "Video Podcasts on YouTube",
      "rating": 3,
      "opportunity": "Brands can sponsor video podcasts to reach engaged audiences seeking in-depth content.",
      "risk": "The oversaturation of podcasts may make it challenging for new entries to gain traction."
    },
    {
      "title": "Fusion of Fashion and Food",
      "rating": 4,
      "opportunity": "Collaborations between fashion brands and eateries can create unique experiential marketing opportunities.",
      "risk": "Misalignment between brand identities may confuse consumers and dilute brand messaging."
    },
    {
      "title": "Decentralized Social Networks",
      "rating": 3,
      "opportunity": "Brands can explore emerging platforms that prioritize user control and privacy, appealing to tech-savvy audiences.",
      "risk": "These platforms may have smaller user bases, limiting reach and impact."
    },
    {
      "title": "Indie Sleaze Revival",
      "rating": 3,
      "opportunity": "Brands can tap into nostalgia by incorporating early 2000s aesthetics into their marketing campaigns.",
      "risk": "The niche appeal may not resonate with broader audiences, limiting the trend's effectiveness."
    },
    {
      "title": "Increased Focus on Mental Health",
      "rating": 5,
      "opportunity": "Brands promoting mental wellness can engage authentically with audiences by supporting mental health initiatives.",
      "risk": "Insensitive or insincere approaches can lead to criticism and harm brand reputation."
    },
    {
      "title": "User-Generated Content Emphasis",
      "rating": 4,
      "opportunity": "Encouraging customers to create content fosters community and authentic promotion.",
      "risk": "Lack of control over user-generated content can lead to off-brand or negative associations."
    }
  ];
  let twitterTrends = [{
    "title": "Twitter sample ",
    "rating": 0,
    "opportunity": "Twitter sample",
    "risk": "Twitter sample"
  },
  {
    "title": "Twitter sample",
    "rating": 5,
    "opportunity": "Twitter sample",
    "risk": "Twitter sample"
  },
  {
    "title": "Twitter sample",
    "rating": 5,
    "opportunity": "Twitter sample",
    "risk": "Twitter sample"
  },]
  let tiktokTrends = [{
    "title": "Tiktok sample ",
    "rating": 0,
    "opportunity": "Tiktok sample",
    "risk": "Tiktok sample"
  },
  {
    "title": "Tiktok sample",
    "rating": 5,
    "opportunity": "Tiktok sample",
    "risk": "Tiktok sample"
  },
  {
    "title": "Tiktok sample",
    "rating": 5,
    "opportunity": "Tiktok sample",
    "risk": "Tiktok sample"
  },]
  let youtubeTrends = [{
    "title": "Youtube sample ",
    "rating": 0,
    "opportunity": "Youtube sample",
    "risk": "Youtube sample"
  },
  {
    "title": "Youtube sample",
    "rating": 5,
    "opportunity": "Youtube sample",
    "risk": "Youtube sample"
  },
  {
    "title": "Youtube sample",
    "rating": 5,
    "opportunity": "Youtube sample",
    "risk": "Youtube sample"
  },]
  let instagramTrends = [{
    "title": "Instagram sample ",
    "rating": 0,
    "opportunity": "Instagram sample",
    "risk": "Instagram sample"
  },
  {
    "title": "Instagram sample",
    "rating": 5,
    "opportunity": "Instagram sample",
    "risk": "Instagram sample"
  },
  {
    "title": "Instagram sample",
    "rating": 5,
    "opportunity": "Instagram sample",
    "risk": "Instagram sample"
  },]


  switch (socialMedia) {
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

  /* Filters the trends array to include only trends whose title contains the search term */
  const filteredTrends = trends.filter(trend => trend.title.toLowerCase().includes(searchTerm.toLowerCase()));

  return (
    <div className="dashboard">
      {socialMedia == null ? (
        <h1>Hi Group 20!</h1>
      ) : (
        <h1>{socialMedia}</h1>
      )}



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
          <TrendingCard key={index} {...trend} searchTerm={searchTerm} />
        ))}
      </div>
    </div>
  );
};

export default Dashboard;
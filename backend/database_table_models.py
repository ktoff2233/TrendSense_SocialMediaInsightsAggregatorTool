from sqlalchemy import Column, Integer, String, Text, ForeignKey, Date, TIMESTAMP
from sqlalchemy.orm import relationship
from sqlalchemy.orm import declarative_base
from datetime import datetime, timezone
from sqlalchemy.sql.functions import current_date
Base = declarative_base()
# Stores the id for each platform
class Platform(Base):
    __tablename__ = 'Platforms'

    platform_id = Column(Integer, primary_key=True, autoincrement=True)
    platform_name = Column(String(255), unique=True, nullable=False)

    trends = relationship("AITrendResponse", back_populates="platform", cascade="all, delete-orphan")

# Stores the ids for each category
class Category(Base):
    __tablename__ = 'Categories'

    category_id = Column(Integer, primary_key=True, autoincrement=True)
    category_name = Column(String(255), unique=True, nullable=False)

    trend_categories = relationship("TrendCategory", back_populates="category")

# Stores the ids for each safety category
class SafetyCategory(Base):
    __tablename__ = 'SafetyCategories'

    safety_category_id = Column(Integer, primary_key=True, autoincrement=True)
    safety_category_name = Column(String(255), unique=True, nullable=False)

    safety_trend_categories = relationship("SafetyTrendCategory", back_populates="safety_category")

class AITrendResponse(Base):
    __tablename__ = 'AITrendResponses'

    trend_id = Column(Integer, primary_key=True, autoincrement=True)
    platform_id = Column(Integer, ForeignKey('Platforms.platform_id'), nullable=False)
    trend_name = Column(Text, nullable=False)
    summary = Column(Text, nullable=False)
    opportunity = Column(Text, nullable=False)
    risk = Column(Text, nullable=False)
    sentiment = Column(Text, nullable=False)
    branding_strategy = Column(Text, nullable=False)
    general_impact = Column(Text, nullable=False)
    #content_url = Column(Text)
    created_at = Column(Date, default=current_date())


    platform = relationship("Platform", back_populates="trends")
    safety_trend_categories = relationship("SafetyTrendCategory", back_populates="trend")
    trend_categories = relationship("TrendCategory", back_populates="trend")
    youtube_trend_data = relationship("YoutubeTrendData", uselist=False, back_populates="trend")
    tiktok_video_data = relationship("TikTokVideoData", uselist=False, back_populates="trend")
    twitter_trend_data = relationship("TwitterTrendData", uselist=False, back_populates="trend")
    twitter_post_volume = relationship("TwitterPostVolume", uselist=False, back_populates="trend")
    trend_urls = relationship("TrendUrl", back_populates="trend", cascade="all, delete-orphan")

class SafetyTrendCategory(Base):
    __tablename__ = 'SafetyTrendCategories'

    trend_id = Column(Integer, ForeignKey('AITrendResponses.trend_id'), primary_key=True)
    safety_category_id = Column(Integer, ForeignKey('SafetyCategories.safety_category_id'), primary_key=True)


    trend = relationship("AITrendResponse", back_populates="safety_trend_categories")
    safety_category = relationship("SafetyCategory", back_populates="safety_trend_categories")

class TrendCategory(Base):
    __tablename__ = 'TrendCategories'

    trend_id = Column(Integer, ForeignKey('AITrendResponses.trend_id'), primary_key=True)
    category_id = Column(Integer, ForeignKey('Categories.category_id'), primary_key=True)

    trend = relationship("AITrendResponse", back_populates="trend_categories")
    category = relationship("Category", back_populates="trend_categories")

class YoutubeTrendData(Base):
    __tablename__ = 'YoutubeTrendsData'

    trend_id = Column(Integer, ForeignKey('AITrendResponses.trend_id'), primary_key=True)
    title = Column(String(100))
    author = Column(String(100))
    like_count = Column(Integer, default=0)
    comment_count = Column(Integer, default=0)
    view_count = Column(Integer, default=0)
    published_date = Column(String(100))
    length_secs = Column(Integer)
    thumbnail_url = Column(Text)
    description = Column(Text)

    trend = relationship("AITrendResponse", back_populates="youtube_trend_data")

class TikTokVideoData(Base):
    __tablename__ = 'TikTokVideoData'

    trend_id = Column(Integer, ForeignKey('AITrendResponses.trend_id'), nullable=False)
    tiktok_id = Column(String(100), primary_key=True, autoincrement=True)
    author = Column(String(100))
    author_bio = Column(String(100))
    author_region = Column(String(100))
    date = Column(String(100))
    desc = Column(String(100))
    lang = Column(String(100))
    play_count = Column(Integer, default=0)
    like_count = Column(Integer, default=0)
    comment_count = Column(Integer, default=0)
    comments = relationship('TikTokComment', back_populates="tiktok", cascade="all, delete-orphan")

    trend = relationship("AITrendResponse", back_populates="tiktok_video_data")

class TikTokComment(Base):
    __tablename__ = 'TikTokCommentData'

    tiktok_id = Column(String(100), ForeignKey('TikTokVideoData.tiktok_id'), primary_key=True)
    comment = Column(String(100))
    tiktok = relationship('TikTokVideoData', back_populates="comments")

class TwitterTrendData(Base):
    __tablename__ = 'TwitterTrendsData'

    trend_id = Column(Integer, ForeignKey('AITrendResponses.trend_id'), nullable=False)
    twitter_post_id = Column(Integer, primary_key=True, autoincrement=True)
    tweet_name = Column(String(100))
    favourite_count = Column(Integer, default=0)
    reply_count = Column(Integer, default=0)
    retweet_count = Column(Integer, default=0)
    tweet_language = Column(String(20))

    trend = relationship("AITrendResponse", back_populates="twitter_trend_data")

class TwitterPostVolume(Base):
    __tablename__ = 'TwitterPostsVolume'

    trend_id = Column(Integer, ForeignKey('AITrendResponses.trend_id'), primary_key=True)
    tweet_volume = Column(Integer, default=0)

    trend = relationship("AITrendResponse", back_populates="twitter_post_volume")

class TrendUrl(Base):
    __tablename__ = 'TrendUrls'

    trend_id = Column(Integer, ForeignKey('AITrendResponses.trend_id'), primary_key=True)
    trend_url = Column(Text,primary_key=True)

    trend = relationship("AITrendResponse", back_populates="trend_urls")
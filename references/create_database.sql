-- Run platforms, categories, safetycategories first
-- Holds id for platform name
CREATE TABLE IF NOT EXISTS Platforms (
   platform_id INT AUTO_INCREMENT PRIMARY KEY,
   platform_name VARCHAR(255) UNIQUE
);
-- Holds id for categories name
CREATE TABLE IF NOT EXISTS Categories (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(255) UNIQUE
);

-- Holds id for safety categories name
CREATE TABLE IF NOT EXISTS SafetyCategories(
    safety_category_id INT AUTO_INCREMENT PRIMARY KEY,
    safety_category_name VARCHAR(255) UNIQUE
);

-- Create trends run second
CREATE TABLE IF NOT EXISTS AITrendResponses (
    trend_id INT AUTO_INCREMENT PRIMARY KEY,
    platform_id INT NOT NULL,
    summary TEXT NOT NULL,
    opportunity TEXT NOT NULL,
    risk TEXT NOT NULL,
    sentiment TEXT NOT NULL,
    branding_strategy TEXT NOT NULL,
    content_url TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (platform_id) REFERENCES Platforms(platform_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS SafetyCategories(
    safety_category_id INT AUTO_INCREMENT PRIMARY KEY,
    safety_category_name VARCHAR(255) UNIQUE
);

-- Run everything else last
-- Creates table to hold safety trend categories for a trend
CREATE TABLE IF NOT EXISTS SafetyTrendCategories(
    trend_id INT NOT NULL,
    safety_category_id INT NOT NULL,
    PRIMARY KEY (trend_id, safety_category_id),
    FOREIGN KEY (trend_id) REFERENCES AITrendResponses(trend_id) ON DELETE CASCADE,
    FOREIGN KEY (safety_category_id) REFERENCES SafetyCategories(safety_category_id) ON DELETE CASCADE
);

-- Creates table to hold trend categories for a trend
CREATE TABLE IF NOT EXISTS TrendCategories (
    trend_id INT NOT NULL,
    category_id INT NOT NULL,
    PRIMARY KEY (trend_id, category_id),
    FOREIGN KEY (trend_id) REFERENCES AITrendResponses(trend_id) ON DELETE CASCADE,
    FOREIGN KEY (category_id) REFERENCES Categories(category_id) ON DELETE CASCADE
);
-- Creates table to hold youtube trend data
CREATE TABLE IF NOT EXISTS YoutubeTrendData(
    trend_id INT PRIMARY KEY,
    title VARCHAR(100),
    author varchar(100),
    like_count INT DEFAULT 0,
    comment_count INT DEFAULT 0,
    view_count INT DEFAULT 0,
    published_date DATETIME,
    length_secs INT,
    thumbnail_url TEXT,
    description TEXT,
    FOREIGN KEY (trend_id) REFERENCES AITrendResponses(trend_id) ON DELETE CASCADE
);
-- Creates table to hold youtube trend data
CREATE TABLE IF NOT EXISTS TwitterTrendData(
    trend_id INT PRIMARY KEY,
    trend_name VARCHAR(100),
    tweet_name VARCHAR(1000),
    tweet_volume INT DEFAULT 0,
    favourite_count INT DEFAULT 0,
    reply_count INT DEFAULT 0,
    retweet_count INT DEFAULT 0,
    tweet_language VARCHAR(20),
    FOREIGN KEY (trend_id) REFERENCES AITrendResponses(trend_id) ON DELETE CASCADE
);
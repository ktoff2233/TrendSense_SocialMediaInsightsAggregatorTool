CREATE TABLE IF NOT EXISTS trending_content (
    content_id INT AUTO_INCREMENT PRIMARY KEY,
    platform VARCHAR(20) NOT NULL,
    content_link TEXT,
    video_link TEXT,
    summary TEXT,
    opportunities TEXT,
    risks TEXT,
    general_impact TEXT,
    safety_category TEXT,
    general_branding_strategy TEXT,
    other TEXT,
    category VARCHAR(50),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
import mysql.connector

'''
To delete

'''
def execute_sql_script(conn, creation_file):
    if not conn:
        return "Database connection not open"
    cursor = conn.cursor()
    with open(creation_file, 'r') as sql_tables:
        sql_setup_script = sql_tables.read()
        all_queries = sql_setup_script.split(';')
        for query in all_queries:
            query = query.strip()
            if query:
                cursor.execute(query + ";")
    conn.commit()
    cursor.close()
def Nexecute_sql_script(enginge):
    pass
def get_trend_by_platform_date(conn, start_date, end_date, platform_name):
    if not conn:
        return "Database connection not open"
    cursor = conn.cursor()
    start_date_format = start_date.strftime('%y-%m-%d')
    end_date_format = end_date.strftime('%y-%m-%d')
    get_trend_query = """
    SELECT 
    t.*,
    GROUP_CONCAT(DISTINCT c.category_name SEPARATOR ', ') AS categories, 
    GROUP_CONCAT(DISTINCT sc.safety_category_name SEPARATOR ', ') AS safety_categories
    FROM Trends t
    JOIN Platforms p ON t.platform_id = p.platform_id
    JOIN TrendCategories tc ON t.trend_id = tc.trend_id
    JOIN Categories c ON tc.category_id = c.category_id
    JOIN SafetyTrendCategories tsc ON t.trend_id = tsc.trend_id
    JOIN SafetyCategories sc ON tsc.safety_category_id = sc.safety_category_id
    WHERE p.platform_name = %s AND t.created_at BETWEEN %s AND %s
    GROUP BY trend_id;
    """
    cursor.execute(get_trend_query.strip(), (platform_name, start_date_format, end_date_format))
    results = cursor.fetchall()
    cursor.close()
    return results

def insert_trending_content(conn, platform_id, summary, opportunity, risk, sentiment, branding_strategy, content_link):
    if not platform_id:
        return "Platform not provided"
    cursor = conn.cursor()
    query = """
        INSERT INTO Trends (platform_id, summary, opportunity, risk, sentiment, branding_strategy, content_link)
        VALUES (%s, %s, %s, %s, %s, %s, %s);
    """

    trend_data = (platform_id, summary, opportunity, risk, sentiment, branding_strategy, content_link)

    cursor.execute(query.strip(), trend_data)
    conn.commit()
    cursor.close()
    return cursor.lastrowid

def get_platform_id(conn, platform_name):
    if not conn:
        return "Database connection not open"
    cursor = conn.cursor()
    get_query = """
    SELECT platform_id
    FROM Platforms
    WHERE platform LIKE %s;
    """.strip()
    cursor.execute(get_query.strip(), (platform_name))
    results = cursor.fetchone()
    cursor.close()
    return results[0] if results else None
def get_category_ids(conn, categories):
    if not conn:
        return "Database connection not open"
    get_query= """
    SELECT category_id
    FROM Categories
    WHERE category_name LIKE %s;
    """.strip()
    cursor = conn.cursor()
    ids = []
    for category in categories:
        cursor.execute(get_query.strip(), (category))
        result = cursor.fetchone()[0]
        if result:
            ids.append(result[0])
    cursor.close()
    return ids
def get_safetycategory_ids(conn, safety_categories):
    if not conn:
        return "Database connection not open"
    get_query= """
    SELECT safety_category_id
    FROM SafetyCategories
    WHERE safety_category_name LIKE %s;
    """.strip()
    cursor = conn.cursor()
    ids = []
    for category in safety_categories:
        cursor.execute(get_query.strip(), (category))
        result = cursor.fetchone()[0]
        if result:
            ids.append(result[0])
    cursor.close()
    return ids
def insert_trend_categories(conn, trend_id, category_ids):
    if not conn:
        return "Database connection not open"
    cursor = conn.cursor()
    query = """
    INSERT INTO TrendCategories (trend_id, category_id)
    VALUES (%s, %s);
    """
    categories_format = [(trend_id, id) for id in category_ids]
    cursor.executemany(query.strip(), categories_format)
    conn.commit()
    cursor.close()
def insert_trend_safetycategories(conn, trend_id, safety_category_ids):
    if not conn:
        return "Database connection not open"
    cursor = conn.cursor()
    query = """
    INSERT INTO SafetyTrendCategories (trend_id, safety_category_id)
    VALUES (%s, %s);
    """
    safety_categories_format = [(trend_id, id) for id in safety_category_ids]
    cursor.executemany(query.strip(), safety_categories_format)
    conn.commit()
    cursor.close()


def insert_twitter_data(conn, trend_id, tweet_name, favourite_count, reply_count, retweet_count, tweet_language):
    if not conn:
        return "Database connection not open"
    cursor = conn.cursor()
    query = """
    INSERT INTO TwitterTrendData (trend_id,tweet_name,favourite_count,reply_count,retweet_count,tweet_language)    
    """.strip()
    cursor.execute(query,trend_id,tweet_name,favourite_count,reply_count,retweet_count,tweet_language)
    conn.commit()
    cursor.close()

def insert_youtube_data(conn,trend_id, title, author, like_count,comment_count,view_count,published_date,length_secs,thumbnail_url,description):
    if not conn:
        return "Database connection not open"
    cursor = conn.cursor()
    query = """
    INSERT INTO YoutubeTrendData (trend_id, title, author, like_count,comment_count,view_count,published_date,length_secs,thumbnail_url,description)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s);    
    """.strip()
    cursor.execute(query, trend_id, title, author, like_count,comment_count,view_count,published_date,length_secs,thumbnail_url,description)
    conn.commit()
    cursor.close()



connection = mysql.connector.connect(
    host="",
    user="",
    password="",
    database="",
)
connection.close()

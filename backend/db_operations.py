import mysql.connector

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

def get_trend_analysis(conn, start_date, end_date, platform = None, category = None):
    if not conn:
        return "Database connection not open"
    cursor = conn.cursor()
    start_date_format = start_date.strftime('%Y-%m-%d %H:%M:%S')
    end_date_format = end_date.strftime('%Y-%m-%d %H:%M:%S')
    get_query = """
    SELECT * FROM trending_content
    WHERE timestamp BETWEEN %s AND %s
    """
    values = [start_date_format, end_date_format]
    if platform:
        get_query += " AND platform = %s"
        values.append(str(platform))
    if category:
        get_query += " AND category = %s"
        values.append(str(category))

    cursor.execute(get_query, tuple(values))
    results = cursor.fetchall()
    cursor.close()
    return results

def insert_trending_content(conn, platform, content_link, video_link, summary, opportunities, risks,
                            general_impact, safety_category, general_branding_strategy, other, category):
    if not platform:
        return "Platform not provided"
    if not conn:
        return "Database connection not open"
    cursor = conn.cursor()
    query = """
    INSERT INTO trending_content (
        platform, content_link, video_link, summary, opportunities, risks,
        general_impact, safety_category, general_branding_strategy, other, category
    ) 
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
    """
    data = (platform, content_link, video_link, summary, opportunities, risks,
            general_impact, safety_category, general_branding_strategy, other, category)
    cursor.execute(query, data)
    conn.commit()
    cursor.close()

connection = mysql.connector.connect(
    host="",
    user="",
    password="",
    database="",
)
connection.close()

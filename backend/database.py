from contextlib import contextmanager

from fastapi import Depends
from requests import session
from sqlalchemy.orm import sessionmaker, declarative_base, relationship, Session, aliased
from database_table_models import Base, Platform, Category, SafetyCategory, AITrendResponse, SafetyTrendCategory, \
    TrendCategory, YoutubeTrendData, TikTokVideoData, TikTokComment, TwitterTrendData, TwitterPostVolume, TrendUrl
from sqlalchemy import Column, Integer, String, Text, ForeignKey, TIMESTAMP, create_engine, func, text
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime, timedelta
from sqlalchemy.exc import SQLAlchemyError
import os
from dotenv import load_dotenv
from urllib.parse import quote_plus
# password = ""
# encoded_password = quote_plus(password)
import random
load_dotenv()

DATABASE_URL = os.environ.get("DATABASE_URL_Final")

engine = create_engine(DATABASE_URL,
                       pool_size=15,
                       max_overflow=20,
                       pool_timeout=30,
                       echo=False)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def init_db():
    Base.metadata.create_all(bind=engine)


# If getting a new session call with next(get_db())
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
@contextmanager
def get_db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_categories(db: Session):
    """
    Initializes predefined categories in the database if they do not already exist.

    Parameters:
    db (Session): The database session used for querying and inserting data.
    """
    categories = [
        "Sports",
        "News",
        "Politics",
        "Games",
        "Entertainment",
        "Fashion",
        "Music",
        "Comedy",
        "Meme",
        "Video",
        "Technology",
        "Business",
        "Environmental Awareness",
        "Climate Change Concerns",
        "Other"
    ]
    try:
        for category_name in categories:
            exists = db.query(Category).filter_by(category_name=category_name).first()
            if not exists:
                db.add(Category(category_name=category_name))

        db.commit()
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        db.rollback()
        print(f"Unexpected error: {str(e)}")


def init_safety_categories(db: Session):
    """
    Initializes predefined safety categories in the database if they do not already exist.

    Parameters:
    db (Session): The database session used for querying and inserting data.
    """
    safety_categories = [
        "Adult & Explicit Sexual Content",
        "Arms & Ammunition",
        "Crime & Harmful Acts to Individuals and Society and Human Right Violations",
        "Death Injury, or Military Conflict",
        "Online Piracy",
        "Hate Speech & Acts of Aggression",
        "Obscenity and Profanity",
        "Illegal Drugs/Tobacco/E-Cigarettes/Vaping/Alcohol",
        "Spam or Harmful Content",
        "Terrorism",
        "Sensitive Social Issues",
        "Environmental Misinformation",
        "Eco-Terrorism",
        "Other"
    ]

    try:
        for safety_category_name in safety_categories:
            exists = db.query(SafetyCategory).filter_by(safety_category_name=safety_category_name).first()
            if not exists:
                db.add(SafetyCategory(safety_category_name=safety_category_name))

        db.commit()
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        db.rollback()
        print(f"Unexpected error: {str(e)}")


def init_platforms(db: Session):
    """
    Initializes predefined safety categories in the database if they do not already exist.

    Parameters:
    db (Session): The database session used for querying and inserting data.
    """
    platforms = ["Twitter", "YouTube", "TikTok"]
    try:
        for platform in platforms:
            exists = db.query(Platform).filter_by(platform_name=platform).first()
            if not exists:
                db.add(Platform(platform_name=platform))

        db.commit()
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        db.rollback()
        print(f"Unexpected error: {str(e)}")


def create_db():
    Base.metadata.drop_all(bind=engine)
    init_db()
    init_categories(next(get_db()))
    init_safety_categories(next(get_db()))
    init_platforms(next(get_db()))


def insert_trending_content_summary(db: Session, platform_id: int, trend_name: str, summary: str, opportunity: str,
                                    risk: str, sentiment: str, branding_strategy: str):
    try:
        if not platform_id:
            return "Platform not provided"
        new_trend = AITrendResponse(
            platform_id=platform_id,
            trend_name=trend_name,
            summary=summary,
            opportunity=opportunity,
            risk=risk,
            sentiment=sentiment,
            branding_strategy=branding_strategy
        )

        db.add(new_trend)
        db.commit()
        db.refresh(new_trend)

        return new_trend.trend_id
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        db.rollback()
        print(f"Unexpected error: {str(e)}")


def insert_trend_category(db: Session, trend_id, category_id):
    try:
        if not trend_id or not db:
            return "Trend id not provided"
        trend_category = TrendCategory(trend_id=trend_id, category_id=category_id)
        db.add(trend_category)
        db.commit()
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        db.rollback()
        print(f"Unexpected error: {str(e)}")


def insert_trend_safety_category(db: Session, trend_id, safety_category_id):
    try:
        if not trend_id or not db:
            return "Trend id not provided"
        trend_safety_category = SafetyTrendCategory(trend_id=trend_id, safety_category_id=safety_category_id)
        db.add(trend_safety_category)
        db.commit()
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        db.rollback()
        print(f"Unexpected error: {str(e)}")


def insert_youtube_trend_data(db: Session, trend_id: int, title: str, author: str, like_count: int, comment_count: int,
                              view_count: int, published_date: str, length_secs: int, thumbnail_url: str,
                              description: str):
    try:
        if not trend_id:
            return "Trend id not provided"
        youtube_trend_data = YoutubeTrendData(
            trend_id=trend_id,
            title=title,
            author=author,
            like_count=like_count,
            comment_count=comment_count,
            view_count=view_count,
            published_date=published_date,
            length_secs=length_secs,
            thumbnail_url=thumbnail_url,
            description=description
        )
        db.add(youtube_trend_data)
        db.commit()
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        db.rollback()
        print(f"Unexpected error: {str(e)}")


def insert_tiktok_trend_data(db: Session, trend_id: int, author: str, author_bio: str,
                       author_region: str, date: str, desc: str, lang: str, play_count: int, like_count: int,
                       comment_count: int):
    try:
        if not trend_id:
            return "Trend id not provided"

        tiktok_trend_data = TikTokVideoData(
            trend_id=trend_id,
            author=author,
            author_bio=author_bio,
            author_region=author_region,
            date=date,
            desc=desc,
            lang=lang,
            play_count=play_count,
            like_count=like_count,
            comment_count=comment_count,
        )
        db.add(tiktok_trend_data)
        db.commit()
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        db.rollback()
        print(f"Unexpected error: {str(e)}")


# have to fix comments table to composite key of comment and id
def insert_tiktok_comments(db: Session, trend_id: int, comments: list[str]):
    try:
        if not trend_id:
            return "Trend id not provided"
        for comment in comments:
            comment_data = TikTokComment(trend_id=trend_id, comment=comment)
            db.add(comment_data)
        db.commit()

    except SQLAlchemyError as e:
        db.rollback()
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        db.rollback()
        print(f"Unexpected error: {str(e)}")


def insert_trend_url(db: Session, trend_id: int, url: str):
    try:
        if not trend_id or not url:
            return "Trend id not provided"
        trend_url = TrendUrl(trend_id=trend_id, trend_url=url)
        db.add(trend_url)
        db.commit()

    except SQLAlchemyError as e:
        db.rollback()
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        db.rollback()
        print(f"Unexpected error: {str(e)}")


def insert_twitter_trend_data(db: Session, trend_id: int, tweet_name: str, favourite_count: int, reply_count: int,
                              retweet_count: int, tweet_language: str):
    try:
        twitter_trend_data = TwitterTrendData(
            trend_id=trend_id,
            tweet_name=tweet_name,
            favourite_count=favourite_count,
            reply_count=reply_count,
            retweet_count=retweet_count,
            tweet_language=tweet_language
        )
        db.add(twitter_trend_data)
        db.commit()

    except SQLAlchemyError as e:
        db.rollback()
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        db.rollback()
        print(f"Unexpected error: {str(e)}")


def insert_twitter_post_volume(db: Session, trend_id: int, tweet_volume: int):
    try:
        twitter_post_volume = TwitterPostVolume(
            trend_id=trend_id,
            tweet_volume=tweet_volume
        )

        db.add(twitter_post_volume)
        db.commit()

    except SQLAlchemyError as e:
        db.rollback()
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        db.rollback()
        print(f"Unexpected error: {str(e)}")


#Get content
def get_trends_by_platform_date(db: Session, start_date, end_date, platform_name: str, query_limit: int = 50,
                                offset: int = 0,category_filter = None,safety_category_filter:str = None):
    try:
        start_date_format = start_date.strftime('%Y-%m-%d')
        end_date_format = end_date.strftime('%Y-%m-%d')
        if platform_name.lower() == "twitter":
            order_by_clause = "ORDER BY tpv.tweet_volume DESC"
        elif platform_name.lower() == "youtube":
            order_by_clause = "ORDER BY ytd.view_count DESC"
        elif platform_name.lower() == "tiktok":
            order_by_clause = "ORDER BY tv.play_count DESC"
        else:
            order_by_clause = "ORDER BY t.created_at DESC"
        get_trend_query = f"""
            SELECT 
            t.*,
            GROUP_CONCAT(DISTINCT c.category_name) AS categories, 
            GROUP_CONCAT(DISTINCT sc.safety_category_name ) AS safety_categories,
            GROUP_CONCAT(DISTINCT tu.trend_url) AS trend_urls
            FROM AITrendResponses t
            JOIN Platforms p ON t.platform_id = p.platform_id
            JOIN TrendCategories tc ON t.trend_id = tc.trend_id
            JOIN Categories c ON tc.category_id = c.category_id
            JOIN SafetyTrendCategories tsc ON t.trend_id = tsc.trend_id
            JOIN SafetyCategories sc ON tsc.safety_category_id = sc.safety_category_id
            LEFT JOIN TrendUrls tu ON t.trend_id = tu.trend_id
            LEFT JOIN TwitterPostsVolume tpv ON t.trend_id = tpv.trend_id
            LEFT JOIN YoutubeTrendsData ytd ON t.trend_id = ytd.trend_id
            LEFT JOIN TikTokVideoData tv ON t.trend_id = tv.trend_id
            WHERE p.platform_name = :platform_name AND t.created_at BETWEEN :start_date AND :end_date
            GROUP BY t.trend_id
            """.strip()
        # if category_filter not in (None, ""):
        #     get_trend_query += "\nHAVING FIND_IN_SET(:category_filter, categories)"
        #
        # if safety_category_filter not in (None, ""):
        #     if category_filter not in (None, ""):
        #         get_trend_query += " AND FIND_IN_SET(:safety_category_filter, safety_categories)"
        #     else:
        #         get_trend_query += " HAVING FIND_IN_SET(:safety_category_filter, safety_categories)"
        if category_filter:
            get_trend_query += """\nHAVING categories LIKE :category_filter
                OR categories LIKE ',%' || :category_filter || ',%' 
                OR categories LIKE :category_filter || ',%' 
                OR categories LIKE '%,' || :category_filter
            """

        # Apply the safety category filter if it's present
        if safety_category_filter:
            if category_filter:
                get_trend_query += " AND "  # Ensure both filters are applied together
            else:
                get_trend_query += " HAVING "
            get_trend_query += """(safety_categories LIKE :safety_category_filter
                    OR safety_categories LIKE ',%' || :safety_category_filter || ',%' 
                    OR safety_categories LIKE :safety_category_filter || ',%' 
                    OR safety_categories LIKE '%,' || :safety_category_filter)"""

        get_trend_query += f"\n{order_by_clause}"
        if query_limit > 0:
            get_trend_query += "\nLIMIT :query_limit"
        if offset > 0:
            get_trend_query += "\nOFFSET :offset"
        get_trend_query += ";"
        result = db.execute(text(get_trend_query), {
            'platform_name': platform_name,
            'start_date': start_date_format,
            'end_date': end_date_format,
            'query_limit': query_limit,
            'offset': offset,
            'category_filter':category_filter,
            'safety_category_filter':safety_category_filter
        })

        trends = result.fetchall()

        return trends
    except SQLAlchemyError as e:
        print(f"Error during database operation: {str(e)}")
        return None
    except Exception as e:
        print(f"Unexpected error: {str(e)}")
        return None



def get_twitter_trend_data(db: Session, start_date, end_date, query_limit: int = 0):
    try:
        start_date_format = start_date.strftime('%Y-%m-%d')
        end_date_format = end_date.strftime('%Y-%m-%d')
        get_trend_data_query = """
            SELECT 
                t.trend_id,
                t.tweet_name,
                t.favourite_count AS total_favourites,
                t.reply_count AS total_replies,
                t.retweet_count AS total_retweets,
                t.tweet_language,
                ait.created_at
            FROM TwitterTrendsData t
            JOIN AITrendResponses ait ON t.trend_id = ait.trend_id
            WHERE ait.created_at BETWEEN :start_date AND :end_date
            GROUP BY t.trend_id, t.tweet_name, t.tweet_language, ait.created_at
            ORDER BY t.trend_id
        """.strip()
        if query_limit > 0:
            get_trend_data_query += " LIMIT :query_limit"
        get_trend_data_query += ";"
        result = db.execute(text(get_trend_data_query), {
            'start_date': start_date_format,
            'end_date': end_date_format,
            'query_limit': query_limit  # Pass the limit as a parameter
        })
        return result.fetchall()
    except SQLAlchemyError as e:
        print(f"Error during database operation: {str(e)}")
        return None
    except Exception as e:
        print(f"Unexpected error: {str(e)}")
        return None

def get_youtube_trend_data(db: Session, start_date, end_date, query_limit: int = 0):
    try:
        start_date_format = start_date.strftime('%Y-%m-%d')
        end_date_format = end_date.strftime('%Y-%m-%d')
        get_trend_data_query = """
            SELECT 
                yt.title,
                yt.author,
                yt.like_count,
                yt.comment_count,
                yt.view_count,
                yt.published_date,
                yt.length_secs
            FROM YoutubeTrendsData yt
            JOIN AITrendResponses ait ON yt.trend_id = ait.trend_id
            WHERE ait.created_at BETWEEN :start_date AND :end_date
            ORDER BY yt.trend_id
        """.strip()
        if query_limit > 0:
            get_trend_data_query += " LIMIT :query_limit"
        get_trend_data_query += ";"
        result = db.execute(text(get_trend_data_query), {
            'start_date': start_date_format,
            'end_date': end_date_format,
            'query_limit': query_limit  # Pass the limit as a parameter
        })
        return result.fetchall()
    except SQLAlchemyError as e:
        print(f"Error during database operation: {str(e)}")
        return None
    except Exception as e:
        print(f"Unexpected error: {str(e)}")
        return None


def get_tiktok_video_data(db: Session, start_date, end_date, query_limit: int = 0):
    try:
        start_date_format = start_date.strftime('%Y-%m-%d')
        end_date_format = end_date.strftime('%Y-%m-%d')
        get_trend_data_query = """
            SELECT 
                tt.author,
                tt.author_region,
                tt.lang,
                tt.play_count,
                tt.like_count,
                tt.comment_count
            FROM TikTokVideoData tt
            JOIN AITrendResponses ait ON tt.trend_id = ait.trend_id
            WHERE ait.created_at BETWEEN :start_date AND :end_date
            ORDER BY tt.trend_id
        """.strip()
        if query_limit > 0:
            get_trend_data_query += " LIMIT :query_limit"
        get_trend_data_query += ";"
        result = db.execute(text(get_trend_data_query), {
            'start_date': start_date_format,
            'end_date': end_date_format,
            'query_limit': query_limit  # Pass the limit as a parameter
        })
        return result.fetchall()
    except SQLAlchemyError as e:
        print(f"Error during database operation: {str(e)}")
        return None
    except Exception as e:
        print(f"Unexpected error: {str(e)}")
        return None


def get_platform_id(db: Session, platform_name: str):
    try:
        platform = db.query(Platform).filter(Platform.platform_name == platform_name.capitalize()).first()
        if platform:
            return platform.platform_id
        else:
            return None
    except SQLAlchemyError as e:
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        print(f"Unexpected error: {str(e)}")


def get_category_id(db: Session, category_name: str):
    try:
        category = db.query(Category).filter(Category.category_name == category_name).first()
        if category:
            return category.category_id
        else:
            return None
    except SQLAlchemyError as e:
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        print(f"Unexpected error: {str(e)}")


def get_safety_category_id(db: Session, safety_category_name: str):
    try:
        safety_category = db.query(SafetyCategory).filter(
            SafetyCategory.safety_category_name == safety_category_name).first()
        if safety_category:
            return safety_category.safety_category_id
        else:
            return None

    except SQLAlchemyError as e:
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        print(f"Unexpected error: {str(e)}")


def get_twitter_post_volume(db: Session, trend_id: int):
    try:
        twitter_post_volume = db.query(TwitterPostVolume).filter(TwitterPostVolume.trend_id == trend_id).first()

        if twitter_post_volume:
            return twitter_post_volume.tweet_volume
        else:
            return None
    except SQLAlchemyError as e:
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        print(f"Unexpected error: {str(e)}")


def get_all_platforms(db: Session):
    try:
        platforms = db.query(Platform).all()
        return platforms
    except SQLAlchemyError as e:
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        print(f"Unexpected error: {str(e)}")


def get_all_categories(db: Session):
    try:
        categories = db.query(Category).all()
        return categories
    except SQLAlchemyError as e:
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        print(f"Unexpected error: {str(e)}")


def get_all_safety_categories(db: Session):
    try:
        safety_categories = db.query(SafetyCategory).all()
        return safety_categories
    except SQLAlchemyError as e:
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        print(f"Unexpected error: {str(e)}")


def get_all_trend_categories(db: Session, start_date, end_date,platform_name: str,query_limit: int = 50):
    try:
        start_date_format = start_date.strftime('%Y-%m-%d')
        end_date_format = end_date.strftime('%Y-%m-%d')
        get_trend_categories_query = """
            SELECT 
                tc.trend_id,
                GROUP_CONCAT(DISTINCT c.category_name) AS categories
            FROM TrendCategories tc
            JOIN Categories c ON tc.category_id = c.category_id
            JOIN AITrendResponses ait ON tc.trend_id = ait.trend_id
            JOIN Platforms p ON ait.platform_id = p.platform_id
            WHERE ait.created_at BETWEEN :start_date AND :end_date
              AND p.platform_name = :platform_name
            GROUP BY tc.trend_id
        """.strip()
        if query_limit > 0:
            get_trend_categories_query += " LIMIT :query_limit"
        get_trend_categories_query += ";"
        result = db.execute(text(get_trend_categories_query), {
            'start_date': start_date_format,
            'end_date': end_date_format,
            'platform_name':platform_name,
            'query_limit': query_limit  # Pass the limit as a parameter
        })

        trends = result.fetchall()

        return trends
    except SQLAlchemyError as e:
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        print(f"Unexpected error: {str(e)}")


def get_all_trend_safety_categories(db: Session, start_date, end_date,platform_name: str,query_limit: int = 50):
    try:
        start_date_format = start_date.strftime('%Y-%m-%d')
        end_date_format = end_date.strftime('%Y-%m-%d')
        get_trend_safety_categories_query = """
        SELECT
        stc.trend_id,
        GROUP_CONCAT(DISTINCT sc.safety_category_name) AS safety_categories
        FROM SafetyTrendCategories stc
        JOIN SafetyCategories sc ON stc.safety_category_id = sc.safety_category_id
        JOIN AITrendResponses ait ON stc.trend_id = ait.trend_id
        JOIN Platforms p ON ait.platform_id = p.platform_id
        WHERE ait.created_at BETWEEN :start_date AND :end_date
          AND p.platform_name = :platform_name
        GROUP BY stc.trend_id
        """.strip()
        if query_limit > 0:
            get_trend_safety_categories_query += " LIMIT :query_limit"
        get_trend_safety_categories_query += ";"
        result = db.execute(text(get_trend_safety_categories_query), {
            'start_date': start_date_format,
            'end_date': end_date_format,
            'platform_name':platform_name,
            'query_limit': query_limit  # Pass the limit as a parameter
        })

        trends = result.fetchall()

        return trends
    except SQLAlchemyError as e:
        print(f"Error during database operation: {str(e)}")
    except Exception as e:
        print(f"Unexpected error: {str(e)}")


def get_trend_by_id(db: Session, trend_id: int):
    try:
        get_trend_query = """
            SELECT 
            t.*,
            GROUP_CONCAT(DISTINCT c.category_name) AS categories, 
            GROUP_CONCAT(DISTINCT sc.safety_category_name) AS safety_categories,
            GROUP_CONCAT(DISTINCT tu.trend_url) AS trend_urls
            FROM AITrendResponses t
            LEFT JOIN TrendCategories tc ON t.trend_id = tc.trend_id
            LEFT JOIN Categories c ON tc.category_id = c.category_id
            LEFT JOIN SafetyTrendCategories tsc ON t.trend_id = tsc.trend_id
            LEFT JOIN SafetyCategories sc ON tsc.safety_category_id = sc.safety_category_id
            LEFT JOIN TrendUrls tu ON t.trend_id = tu.trend_id
            WHERE t.trend_id = :trend_id
            GROUP BY t.trend_id;
        """

        result = db.execute(text(get_trend_query), {"trend_id": trend_id})
        trend = result.fetchone()

        return trend
    except SQLAlchemyError as e:
        print(f"Error during database operation: {str(e)}")
        return None
    except Exception as e:
        print(f"Unexpected error: {str(e)}")
        return None

def get_tweet_volume_by_trend_id(db: Session, trend_id: int) -> int:
    try:
        volume_record = db.query(TwitterPostVolume).filter(TwitterPostVolume.trend_id == trend_id).first()
        return volume_record.tweet_volume if volume_record else 0
    except SQLAlchemyError as e:
        print(f"Database error: {e}")
        return 0
    except Exception as e:
        print(f"Unexpected error: {e}")
        return 0

    # for i in range(12,16):
#     insert_twitter_post_volume(next(get_db()), i,1200+i)
# start_date = datetime.now() - timedelta(days=10)
# end_date = datetime.now()
# with get_db_session() as db:
#     print(get_all_trend_safety_categories(db, start_date, end_date,"Twitter"))
# # trends = get_trends_by_platform_date(start_date, end_date, "Twitter", 10,0,next(get_db()))
# #
# trends2 = get_trends_by_platform_date(next(get_db()), start_date, end_date, "Twitter", 1,4)
# # print(trends)
# print(trends2)
# # print(type(trends))
#
# print(get_platform_id(next(get_db()), "Twitter"))
# print(get_safety_category_id(next(get_db()), "Adult & Explicit Sexual Content"))
# print(get_category_id(next(get_db()), "Entertainment"))
# print(get_twitter_post_volume(next(get_db()), 1))

# start_date = datetime.now() - timedelta(days=30)
# end_date = datetime.now()
# print(get_all_trend_safety_categories(next(get_db()), start_date,end_date,"Youtube",50 ))
# # print(get_youtube_trend_data(next(get_db()), start_date, end_date))
# print(get_tiktok_video_data(next(get_db()), start_date,end_date))
# trend_data = get_twitter_trend_data(next(get_db()), start_date, end_date)
# # print(trend_data)
# start_date = datetime.now() - timedelta(days=30)
# end_date = datetime.now()
# print(get_all_trend_safety_categories(next(get_db()), start_date, end_date, 10))

#insert_trending_content_summary(next(get_db()), 1, "Roger", "blah blah", "suck it", "everything", "nothing", "dont")

#insert_youtube_trend_data(next(get_db()), 46, "Roger", "dave", 12,124,12,"345678",232,"2354","23556")

#insert_tiktok_data(next(get_db()), 45, "aagvoe","guyijo","tgyh", "56789", "xdhj","yu",45678,9876,34567)
# comments= ["a","b","c","d","e","f","g"]
# insert_tiktok_comments(next(get_db()), 23, comments)

# start_date = datetime.now() - timedelta(days=10)
# end_date = datetime.now()
#
# #print(get_twitter_trend_data(next(get_db()), start_date,end_date))
# # print(get_all_trend_safety_categories(next(get_db()), start_date, end_date))
# print(get_trend_by_id(next(get_db()), 46))


# print(get_trends_by_platform_date(next(get_db()),start_date,end_date,"Twitter",30,0,"News","Adult & Explicit Sexual Content"))
# with get_db_session() as db:
#     print(get_trend_by_id(db, 1))

d
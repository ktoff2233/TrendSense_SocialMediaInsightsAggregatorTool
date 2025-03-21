from requests import session
from sqlalchemy.orm import sessionmaker,declarative_base, relationship
from database_table_models import Base, Platform, Category, SafetyCategory, AITrendResponse, SafetyTrendCategory, TrendCategory, YoutubeTrendData, TwitterTrendData, TwitterPostVolume
from sqlalchemy import Column, Integer, String, Text, ForeignKey, TIMESTAMP, create_engine
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime, timedelta

import os
from dotenv import load_dotenv
load_dotenv()
DATABASE_URL = os.environ.get("DATABASE_URL")
engine = create_engine(DATABASE_URL, echo=True)
Session = sessionmaker(bind = engine,autoflush = False,autocommit = False)
def init_db():
    Base.metadata.create_all(bind=engine)

# If getting a new session call with next(get_db())
def get_db():
    db = Session()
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
        "Sports", "News", "Politics", "Games", "Entertainment",
        "Fashion", "Music", "Comedy", "Meme", "Video",
        "Technology", "Business", "Other"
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
        'Adult & Explicit Sexual Content',
        'Arms & Ammunition',
        'Crime & Harmful Acts to Individuals and Society and Human Right Violations',
        'Death Injury, or Military Conflict',
        'Online Piracy',
        'Hate Speech & Acts of Aggression',
        'Obscenity and Profanity',
        'Illegal Drugs/Tobacco/E-Cigarettes/Vaping/Alcohol',
        'Spam or Harmful Content',
        'Terrorism',
        'Sensitive Social Issues'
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
    platforms = ["Twitter", "Youtube"]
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

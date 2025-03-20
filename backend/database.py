from requests import session
from sqlalchemy.orm import sessionmaker,declarative_base, relationship
from database_table_models import Base, Platform, Category, SafetyCategory, AITrendResponse, SafetyTrendCategory, TrendCategory, YoutubeTrendData, TwitterTrendData, TwitterPostVolume
from sqlalchemy import Column, Integer, String, Text, ForeignKey, TIMESTAMP, create_engine
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
import os
from dotenv import load_dotenv
load_dotenv()
DATABASE_URL = os.environ.get("DATABASE_URL")
engine = create_engine(DATABASE_URL, echo=True)
Session = sessionmaker(bind = engine,autoflush = False,autocommit = False)
def init_db():
    Base.metadata.create_all(bind=engine)

# If getting an new session call with next(get_db())
def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()
# Base.metadata.drop_all(bind=engine)
# init_db()
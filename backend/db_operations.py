from database import get_db, init_db
from database_table_models import *
from sqlalchemy.orm import Session

def init_categories(db: Session):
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
init_categories(next(get_db()))
init_safety_categories(next(get_db()))
init_platforms(next(get_db()))
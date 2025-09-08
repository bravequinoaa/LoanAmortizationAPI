from app.core.db import DB
from app.config import settings

db_path = settings.db_path
db_type = settings.db_type

db = DB(db_path, db_type)

def get_db():
    return db

def get_session():
    session = db.get_session()
    try:
        yield session
    finally:
        db.close_session(session)
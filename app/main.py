# import os
from app.config import settings
from dotenv import load_dotenv
from fastapi import FastAPI
from sqlalchemy import select

from app.core.db import DB
from app.routers import user, loan

#load_dotenv()
# print(dict(os.environ))

# db_path = os.getenv("DB_PATH")
# db_type = os.getenv("DB_TYPE")

db_path = settings.db_path
db_type = settings.db_type
print(db_path)
print(db_type)

#db = DB(db_path, db_type)
app = FastAPI()
app.include_router(user.router)
app.include_router(loan.router)


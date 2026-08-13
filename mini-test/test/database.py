from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

URL = "mysql+pymysql://root:060207@127.0.0.1:3306/quanlity_test"
engine = create_engine(URL)

Base = declarative_base()
local_session = sessionmaker(
    autoflush=False, bind=engine, expire_on_commit=False, autocommit=False
)

def get_db():
    db = local_session()
    try:
        yield db
    finally:
        db.close()

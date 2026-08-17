from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Database URL (adjust as needed)
DATABASE_URL = "postgresql+psycopg2://postgres:Riyasingh444%40@127.0.0.1:5432/telusko"

# create engine and minimal SessionLocal factory
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
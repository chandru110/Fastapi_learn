from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://postgres:N.Selvam1%40@localhost:5432/Chandru"
engine = create_engine(db_url)
session = sessionmaker(autoflush=False, bind=engine)

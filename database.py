"""
Database configuration and models for Agriculture Advisory App
"""
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./agriculture_app.db")
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Question(Base):
    """Model for storing farmer questions"""
    __tablename__ = "questions"
    
    id = Column(Integer, primary_key=True, index=True)
    farmer_name = Column(String(100), nullable=False)
    question_text = Column(Text, nullable=False)
    category = Column(String(50), nullable=True)
    answer_text = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    is_helpful = Column(Boolean, default=None)
    
    def __repr__(self):
        return f"<Question(id={self.id}, farmer='{self.farmer_name}', category='{self.category}')>"

class FarmerProfile(Base):
    """Model for storing farmer profiles"""
    __tablename__ = "farmer_profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    location = Column(String(100), nullable=True)
    farm_size = Column(String(50), nullable=True)
    primary_crops = Column(String(200), nullable=True)
    phone = Column(String(20), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<FarmerProfile(id={self.id}, name='{self.name}', location='{self.location}')>"

def create_tables():
    """Create all database tables"""
    Base.metadata.create_all(bind=engine)

def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create tables on import
create_tables()

from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from app.database import Base

class Weather(Base):
    __tablename__ = "weather"

    id = Column(Integer, primary_key=True)
    city = Column(String)
    temperature = Column(Float)
    description = Column(String)
    created_at = Column(DateTime, server_default=func.now())

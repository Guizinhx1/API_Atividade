from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.database import Base, engine, get_db
from app.models import Weather
from app.weather import fetch_weather

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Weather API")

@app.post("/weather/{city}")
def save_weather(city: str, db: Session = Depends(get_db)):
    data = fetch_weather(city)

    weather = Weather(
        city=city,
        temperature=data["main"]["temp"],
        description=data["weather"][0]["description"]
    )

    db.add(weather)
    db.commit()
    db.refresh(weather)
    return weather

@app.get("/weather")
def list_weather(db: Session = Depends(get_db)):
    return db.query(Weather).all()

from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///triage.db")
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

class Case(Base):
    __tablename__ = "cases"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(String)
    intent = Column(String)
    risk_score = Column(Float)
    triage_level = Column(String)

Base.metadata.create_all(bind=engine)
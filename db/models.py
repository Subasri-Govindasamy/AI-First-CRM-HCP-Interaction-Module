from sqlalchemy import Column, Integer, String, Text
from db.database import Base

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    doctor_name = Column(String)
    notes = Column(Text)
    summary = Column(Text)
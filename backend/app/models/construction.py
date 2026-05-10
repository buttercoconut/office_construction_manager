# models/construction.py
from sqlalchemy import Column, Integer, String, Date, Float
from sqlalchemy.orm import relationship
from . import Base

class Construction(Base):
    __tablename__ = "constructions"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    address = Column(String, nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=True)
    budget = Column(Float, nullable=False)
    status = Column(String, nullable=False, default="planned")

    # relationships can be added later

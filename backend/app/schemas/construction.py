# schemas/construction.py
from pydantic import BaseModel, Field
from datetime import date

class ConstructionBase(BaseModel):
    name: str = Field(..., example="Main Office Renovation")
    address: str = Field(..., example="123 Main St, Seoul")
    start_date: date = Field(..., example="2024-01-01")
    end_date: date | None = Field(None, example="2024-06-30")
    budget: float = Field(..., example=500000.0)
    status: str = Field("planned", example="planned")

class ConstructionCreate(ConstructionBase):
    pass

class ConstructionUpdate(BaseModel):
    name: str | None = None
    address: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    budget: float | None = None
    status: str | None = None

class Construction(ConstructionBase):
    id: int

    class Config:
        orm_mode = True

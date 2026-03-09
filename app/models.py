from sqlalchemy import Integer,String,Column,Float,DateTime
from app.database import Base
from datetime import datetime

class Quality(Base):
    __tablename__ = "water_quality"

    id = Column(Integer, primary_key=True, index=True)
    aluminium = Column(Float, nullable=False)
    ammonia = Column(Float, nullable = False)
    arsenic = Column(Float, nullable=False)
    barium = Column(Float, nullable = False)
    cadmium = Column(Float, nullable=False)
    chloramine = Column(Float, nullable=False)
    chromium = Column(Float, nullable=False)
    copper = Column(Float, nullable= False)
    flouride = Column(Float, nullable=False)
    bacteria = Column(Float, nullable=False)
    viruses = Column(Float, nullable=False)
    lead = Column(Float, nullable=False)
    nitrates = Column(Float, nullable=False)
    nitrites = Column(Float, nullable=False)
    mercury = Column(Float, nullable=False)
    perchlorate = Column(Float, nullable=False)
    radium = Column(Float, nullable=False)
    selenium = Column(Float, nullable=False)
    silver = Column(Float, nullable=False)
    uranium = Column(Float, nullable=False)
    
    created_at = Column(DateTime, default=datetime.utcnow)
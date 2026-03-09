from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from app.schema import UserInput
from app.database import get_db
from sqlalchemy.orm import Session
from app.database import Base, engine
from model.water_model import Model
from app.models import Quality

app = FastAPI()
Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

@app.get('/')
def root():
    return {'msg':'API working succesfully'}

@app.post('/user_input')
def user_input(data: UserInput, db : Session = Depends(get_db)):
    features = [[
        data.aluminium,
        data.ammonia,
        data.arsenic,
        data.barium,
        data.cadmium,
        data.chloramine,
        data.chromium,
        data.copper,
        data.flouride,
        data.bacteria,
        data.viruses,
        data.lead,
        data.nitrates,
        data.nitrites,
        data.mercury,
        data.perchlorate,
        data.radium,
        data.selenium,
        data.silver,
        data.uranium
    ]]
    
    prediction = Model.predict(features)[0]
    new_prediction = Quality(
        aluminium=data.aluminium,
        ammonia=data.ammonia,
        arsenic=data.arsenic,
        barium=data.barium,
        cadmium=data.cadmium,
        chloramine=data.chloramine,
        chromium=data.chromium,
        copper=data.copper,
        flouride=data.flouride,
        bacteria=data.bacteria,
        viruses=data.viruses,
        lead=data.lead,
        nitrates=data.nitrates,
        nitrites=data.nitrites,
        mercury=data.mercury,
        perchlorate=data.perchlorate,
        radium=data.radium,
        selenium=data.selenium,
        silver=data.silver,
        uranium=data.uranium
    )

    db.add(new_prediction)
    db.commit()
    db.refresh(new_prediction)

    return{'Message':prediction}
from pydantic import BaseModel

class UserInput(BaseModel):

    aluminium : float
    ammonia : float
    arsenic : float
    barium : float
    cadmium : float
    chloramine : float
    chromium : float
    copper : float
    flouride : float
    bacteria : float
    viruses : float
    lead : float
    nitrates : float
    nitrites : float
    mercury : float
    perchlorate : float
    radium : float
    selenium : float
    silver : float
    uranium : float


class ResponsePrediction(BaseModel):
    is_safe : int
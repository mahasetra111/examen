from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optiona

app = FastAPI()

@app.get("/heath")
def answer():
    return "ok"


#------------cree un phones 
class Charactere(BaseModel):
    ram_memory: int
    rom_memory: int

class Phone(BaseModel):
    identifier: str
    brand: str
    model: str
    characteres: Charactere
phones_db: List[Phone] = []

@app.post("/phones", status_code=201)
def create_phone(phone: Phone):
    phones_db.append(phone)
    return {phone}



#--------------avoir les phones
@app.get("/phones", response_model=List[Phone])
def get_phones():
    return phones_db


#-------avoir le phones avec son id 
@app.get("/phones/{id}", response_model=Phone)
def get_phone(id: str):
    for phone in phones_db:
        if phone.identifier == id:
            return phone
    raise HTTPException(status_code=404, detail=f"l id que vous chercher {id} n existe pas ")


#---------- bonus 
@app.put("/phones/{id}/characteres", response_model=Phone)
def update_characteres(id: str, new_characteres: Charactere):
    for phone in phones_db:
        if phone.identifier == id:
            phone.characteres = new_characteres
            return phone
    raise HTTPException(status_code=404, detail=f"le phone avec id :{id} n existe pas")




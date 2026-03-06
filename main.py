from typing import List

from fastapi import Body, FastAPI
from typing import Literal , Annotated
from pydantic import BaseModel, Field

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "System Running PErfectly fine", "status":200}

class Note(BaseModel):
    title: str=Field("ABC", max_length=10, min_length=2)
    description: str=Field("This is a note Description", max_length=100, min_length=5)
    priority: Literal[1,2,3]=1
    id:int=0
notes_local_db: List[Note] = []
notesIndex=1

@app.get("/getNotes")
def getNotes():
    return{"message":"Notes Fetched Successfully", "status":200, "data":notes_local_db}

@app.post("/addNote")
def addNotes(note: Annotated[Note|None ,  Body()]  ):
    global notes_local_db
    global notesIndex
    note.id=notesIndex
    notesIndex+=1
    notes_local_db.append(note)
    return {"message": "Note Added Successfully", "status": 200, "My Notes":note}


@app.delete("/deleteNote/{id}")
def deleteNote(id: int):
    global notes_local_db
    for note in notes_local_db:
        print(note)
        if note.id ==id:
            print(note.id)
            notes_local_db.remove(note)
            return {"message": "Note Deleted Successfully", "status": 200}
    return {"message": "Note Not Found", "status": 404}


    # notes_local_db = [note for note in notes_local_db if note.id != id]
    # return {"message": "Note Deleted Successfully", "status": 200}

from pydantic import BaseModel

class Todocreate(BaseModel):
    title: str

class Todoresponse(BaseModel):
    id:int
    title: str

class Todoupdate(BaseModel):
    title :str

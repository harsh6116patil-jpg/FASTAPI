from fastapi import FastAPI
from pydantic import BaseModel
from typing import Any

app = FastAPI()

users = []
class User(BaseModel) :
    name : str
    age : int 
    password : Any

class response(BaseModel):
    name : str 
    age : int 

@app.get("/users",response_model=list[response])
def get_users():
    return users

@app.post("/users")
def create_users(user : User):
    users.append(user)
    return {"message" : "User created"}

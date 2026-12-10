from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

Users = []

class User(BaseModel):
    name : str 
    age : int

@app.get("/")
def home():
    return {"message":"Welcome Home"}

@app.post("/user")
def add_user(user : User):
    Users.append(user)
    return {"message":"User added",
            "data":user}

@app.get("/user")
def get_users():
    return Users



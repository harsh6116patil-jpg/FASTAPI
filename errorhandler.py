from fastapi import FastAPI,HTTPException,Request
from fastapi.responses import JSONResponse

app = FastAPI()

class usernotfound(Exception):
    def __init__(self,name):
        self.name = name

@app.exception_handler(usernotfound)
def user_not_found(request : Request , exc : usernotfound):
    return  JSONResponse(
        status_code=404,
        content={
            "error":"User Not Found",
            "message":f"Try again {exc.name} not found"
        }
    )
    

@app.get("/user/{name}")
def get_user(name : str):
    if name != "Harsh" :
        raise usernotfound(name)
    return {
        "message":"Done",
        "users_added":"Success"
        }
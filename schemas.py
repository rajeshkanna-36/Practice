from pydantic import BaseModel

class login(BaseModel):
    emailid : str
    password : str

class signup(login):
    id : int
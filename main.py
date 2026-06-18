from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from model import Logindb
from database import get_db, engine, Base
from schemas import login, signup

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/login")
def login_point(user : login, db : Session=Depends(get_db)):

    db_user = db.query(Logindb).filter(Logindb.emailid==user.emailid,Logindb.password==user.password)

    if db_user:
        return{"Message" ," Login Sucessful"}
    
    return{"Message","inavlid credential"}

@app.post("/signup")
def signup_point(user : signup, db : Session = Depends(get_db)):

    newuser = Logindb(
        id = user.id,
        emailid = user.emailid,
        password = user.password
    )
    
    db.add(newuser)
    db.commit()

    return {"user Created"}
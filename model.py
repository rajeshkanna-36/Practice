from sqlalchemy import Column, Integer, String
from database import Base


class Logindb(Base):

    __tablename__ = "Login_Credential"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    emailid = Column(String(50), nullable=True )
    password = Column(String(50), nullable=False)




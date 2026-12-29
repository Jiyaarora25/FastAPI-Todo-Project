from pydantic import BaseModel, EmailStr

class Register(BaseModel):
    firstname: str
    lastname: str
    email: EmailStr
    password: str

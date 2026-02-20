from pydantic import BaseModel, EmailStr

class RegisterSchema(BaseModel):
    username: str
    age: int
    gender: str
    email: EmailStr
    password: str

class LoginSchema(BaseModel):
    username: str
    password: str

class ProfileUpdateSchema(BaseModel):
    username: str | None = None
    password: str | None = None

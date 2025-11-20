from pydantic import BaseModel, EmailStr
from datetime import datetime


class UserCreate(BaseModel):
    email : EmailStr
    password: str



class UserLogin(BaseModel):
    email: EmailStr
    password: str



class UserRead(BaseModel):
    id: int
    email: EmailStr

    model_config = {
        "from_attributes": True
    }



class NoteCreate(BaseModel):
    title: str
    content: str | None = None



class NoteUpdate(BaseModel):
    title: str | None = None
    content: str | None = None



class NoteRead(BaseModel):
    id: int 
    title: str
    content: str | None
    created_at: datetime
    updated_at: datetime
    owner_id: int


    model_config = {
        "from_attributes": True
    }
from pydantic import BaseModel

class UserBase(BaseModel):
    username: str
    
class UserCreate(UserBase):
    password : str

class UserOut(BaseModel):
    id: int
    username: str
    
    class Config:
        from_attributes = True
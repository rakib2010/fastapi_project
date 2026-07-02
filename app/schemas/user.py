from datetime import datetime
from pydantic import BaseModel, EmailStr


class UserRegistrationRequest(BaseModel):
    username: str
    first_name: str
    last_name: str
    email: EmailStr
    phone: str
    password: str


class UserLoginRequest(BaseModel):
    email: EmailStr
    password: str


class UserLoginResponse(BaseModel):
    access_token: str
    token_type: str = 'bearer'




class UserProfileResponse(BaseModel):
    id: int
    username: str
    first_name: str
    last_name: str
    email: EmailStr
    phone: str
    created_at: datetime
    updated_at: datetime



class UserUpdateRequest(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: str
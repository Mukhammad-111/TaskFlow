from pydantic import BaseModel, EmailStr, Field


class UserLogin(BaseModel):
    email: EmailStr = Field(max_length=255)
    password: str = Field(min_length=6, max_length=255)


class UserRegister(UserLogin):
    name: str = Field(min_length=2, max_length=100)


class UserRegisterResponse(BaseModel):
    id: int
    name: str
    email: str


class UserLoginResponse(BaseModel):
    access_token: str
    token_type: str
from pydantic import BaseModel
name: str
type: str
status: str
battery: Optional[int]
location: Optional[str]
mode: Optional[str]
error: Optional[str]
created_at: Optional[datetime]


class Config:
orm_mode = True


class LogCreate(BaseModel):
robot_id: str
message: str


class LogOut(BaseModel):
id: int
robot_id: str
message: str
created_at: Optional[datetime]


class Config:
orm_mode = True


class UserCreate(BaseModel):
username: str
password: str


class Token(BaseModel):
access_token: str
token_type: str = "bearer"
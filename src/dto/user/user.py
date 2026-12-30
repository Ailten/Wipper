from pydantic import BaseModel

class User(BaseModel):
    id: str|None = None
    email: str
    password: str

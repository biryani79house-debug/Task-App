from pydantic import BaseModel

# Use the same Base instance from database


# Pydantic models
class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    completed: bool 

class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    completed: bool | None = None

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    completed: bool
    
    class Config:
        orm_mode = True
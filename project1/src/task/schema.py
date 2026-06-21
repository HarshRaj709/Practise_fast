from pydantic import BaseModel
from uuid import UUID

class TaskSchema(BaseModel):
    title: str
    description: str
    is_completed: bool

class TaskSchemaResponse(BaseModel):
    status: str
    data: TaskSchema
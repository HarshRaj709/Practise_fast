from src.task.schema import TaskSchema
from sqlalchemy.orm import Session
from src.task.models import TaskModel

def create_task(body:TaskSchema, db:Session):
    data = body.model_dump()
    newtask = TaskModel(
        title=data["title"], 
        description=data["description"],
        is_completed=data["is_completed"]
    )
    db.add(newtask)
    db.commit()
    db.refresh(newtask)
    return {
        "status": "Task Created Successfully",
        "data": newtask
        }
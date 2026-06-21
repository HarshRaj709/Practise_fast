from fastapi import APIRouter, Depends
from src.task import controller
from src.task.schema import TaskSchema, TaskSchemaResponse
from src.utils.db import get_db

task_routes = APIRouter(prefix="/task")


@task_routes.post(
    "/create",
    response_model=TaskSchemaResponse,
    status_code=200,
    description="Create new task"
)
def create_task(body:TaskSchema, db=Depends(get_db)):
    return controller.create_task(body, db)
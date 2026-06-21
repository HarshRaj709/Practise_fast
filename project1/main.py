from fastapi import FastAPI
from src.utils.db import Base, engine
from src.user import models
from src.task import models
from src.task.router import task_routes

Base.metadata.create_all(engine)

app = FastAPI(title="Project1")
app.include_router(task_routes)
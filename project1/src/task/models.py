from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import JSONB, UUID
from src.utils.db import Base
from uuid import uuid4

class TaskModel(Base):
    __tablename__ = "user_tasks"
    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    title: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(String)
    is_completed: Mapped[bool] = mapped_column(Boolean, default=False)

    def __repr__(self) -> str:
        return f"Task(id={self.id!r}, title={self.title!r}, description={self.description!r})"


    # Example of relationship
    
    # agents: Mapped[list["Agent"]] = relationship(
    #     "Agent",
    #     secondary=agent_function_tool_association,
    #     back_populates="function_tools",
    #     lazy="selectin",
    # )
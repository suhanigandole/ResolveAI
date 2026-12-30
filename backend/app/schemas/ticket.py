
from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict
from typing import Literal, Optional


class TicketCreate(BaseModel):

    title: str = Field(
        min_length=3,
        max_length=150
    )

    description: str = Field(
        min_length=5
    )

    priority: Literal["Low", "Medium", "High"] = "Medium"


class TicketUpdate(BaseModel):

    title: Optional[str] = Field(
        default=None,
        min_length=3,
        max_length=150
    )

    description: Optional[str] = Field(
        default=None,
        min_length=5
    )

    priority: Optional[
        Literal["Low", "Medium", "High"]
    ] = None

    status: Optional[
        Literal["Open", "In Progress", "Resolved", "Closed"]
    ] = None


class TicketResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    priority: str
    status: str
    created_at: datetime

from __future__ import annotations
from datetime import datetime
from typing import Optional

from sqlmodel import SQLModel, Field


class CallMeta(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    call_id: str = Field(index=True, unique=True)
    category: Optional[str] = Field(default=None, index=True)
    accepted: bool = Field(default=False, index=True)
    homeowner_name: Optional[str] = None
    homeowner_address: Optional[str] = None
    homeowner_phone: Optional[str] = None
    project_description: Optional[str] = None
    urgency: Optional[str] = None
    budget_mentioned: Optional[bool] = None
    budget_range: Optional[str] = None
    call_quality: Optional[str] = None
    ready_to_schedule: Optional[bool] = None
    date_scheduled: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    def touch(self) -> None:
        self.updated_at = datetime.utcnow()

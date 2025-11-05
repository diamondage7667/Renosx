from contextlib import asynccontextmanager
from typing import AsyncIterator, Optional, Union
import os
from pathlib import Path

from sqlmodel import SQLModel, create_engine, select
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine

from models import CallMeta


class Repo:
    def __init__(self, db_url: Optional[str] = None) -> None:
        """
        Initialize the repository with a database URL.
        If no URL is provided, it will use SQLite with a path appropriate for the environment.
        """
        if db_url is None:
            # Default to SQLite with a path that works in both local and Vercel environments
            db_path = Path("/tmp/ui_state.db" if os.getenv('VERCEL') == '1' else "./ui_state.db")
            db_path.parent.mkdir(parents=True, exist_ok=True)
            db_url = f"sqlite+aiosqlite:///{db_path}"
        
        self._engine = create_async_engine(
            db_url,
            echo=os.getenv('SQL_ECHO', 'false').lower() == 'true',
            future=True,
            connect_args={"check_same_thread": False} if "sqlite" in db_url else {}
        )

    async def init(self) -> None:
        """Initialize the database by creating all tables."""
        async with self._engine.begin() as conn:
            await conn.run_sync(SQLModel.metadata.create_all)

    @asynccontextmanager
    async def session(self) -> AsyncIterator[AsyncSession]:
        """Provide a transactional scope around a series of operations."""
        async with AsyncSession(self._engine, expire_on_commit=False) as session:
            try:
                yield session
                await session.commit()
            except Exception:
                await session.rollback()
                raise
            finally:
                await session.close()

    async def upsert_call_meta(
        self,
        call_id: str,
        *,
        category: Optional[str] = None,
        homeowner_name: Optional[str] = None,
        homeowner_address: Optional[str] = None,
        homeowner_phone: Optional[str] = None,
        project_description: Optional[str] = None,
        urgency: Optional[str] = None,
        budget_mentioned: Optional[bool] = None,
        budget_range: Optional[str] = None,
        call_quality: Optional[str] = None,
        ready_to_schedule: Optional[bool] = None,
        date_scheduled: Optional[str] = None,
        accepted: bool = False,
    ) -> None:
        """Upsert call metadata."""
        async with self.session() as session:
            # Check if record exists
            result = await session.execute(
                select(CallMeta).where(CallMeta.call_id == call_id)
            )
            call_meta = result.scalar_one_or_none()

            if call_meta is None:
                # Create new record
                call_meta = CallMeta(
                    call_id=call_id,
                    category=category,
                    homeowner_name=homeowner_name,
                    homeowner_address=homeowner_address,
                    homeowner_phone=homeowner_phone,
                    project_description=project_description,
                    urgency=urgency,
                    budget_mentioned=budget_mentioned,
                    budget_range=budget_range,
                    call_quality=call_quality,
                    ready_to_schedule=ready_to_schedule,
                    date_scheduled=date_scheduled,
                    accepted=accepted,
                )
                session.add(call_meta)
            else:
                # Update existing record
                if category is not None:
                    call_meta.category = category
                if homeowner_name is not None:
                    call_meta.homeowner_name = homeowner_name
                if homeowner_address is not None:
                    call_meta.homeowner_address = homeowner_address
                if homeowner_phone is not None:
                    call_meta.homeowner_phone = homeowner_phone
                if project_description is not None:
                    call_meta.project_description = project_description
                if urgency is not None:
                    call_meta.urgency = urgency
                if budget_mentioned is not None:
                    call_meta.budget_mentioned = budget_mentioned
                if budget_range is not None:
                    call_meta.budget_range = budget_range
                if call_quality is not None:
                    call_meta.call_quality = call_quality
                if ready_to_schedule is not None:
                    call_meta.ready_to_schedule = ready_to_schedule
                if date_scheduled is not None:
                    call_meta.date_scheduled = date_scheduled
                if accepted:
                    call_meta.accepted = accepted
                call_meta.touch()

            await session.commit()

    async def get_call_meta(self, call_id: str) -> Optional[CallMeta]:
        """Get call metadata by call ID."""
        async with self.session() as session:
            result = await session.execute(
                select(CallMeta).where(CallMeta.call_id == call_id)
            )
            return result.scalar_one_or_none()

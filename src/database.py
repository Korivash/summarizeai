
import os
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import Column, String, DateTime, Enum, Uuid, ForeignKey
from sqlalchemy.sql import func
import uuid
from sqlalchemy.orm import relationship

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_async_engine(DATABASE_URL, echo=True)

Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    user_id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    api_key = Column(String, unique=True, nullable=False, default=uuid.uuid4)
    rate_limit = Column(Integer, default=100) # Example default
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    summary_requests = relationship("SummaryRequest", back_populates="user")


class SummaryRequest(Base):
    __tablename__ = "summary_requests"

    request_id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    user_id = Column(Uuid, ForeignKey("users.user_id"))
    input_url = Column(String, nullable=True)
    input_text = Column(String, nullable=True)
    input_audio_s3_key = Column(String, nullable=True)
    summary_length = Column(String, nullable=True) # Consider Enum
    summary_focus = Column(String, nullable=True)
    status = Column(String, nullable=False, default="pending") # Consider Enum
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)

    user = relationship("User", back_populates="summary_requests")
    summary_result = relationship("SummaryResult", back_populates="summary_request", uselist=False) # One-to-one


class SummaryResult(Base):
    __tablename__ = "summary_results"

    result_id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    request_id = Column(Uuid, ForeignKey("summary_requests.request_id"))
    summary_text = Column(String, nullable=True) # Allow null for errors
    error_message = Column(String, nullable=True)

    summary_request = relationship("SummaryRequest", back_populates="summary_result")



async def create_db_and_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_summary_request(request_id: str, db: AsyncSession):
    result = await db.execute(
        select(SummaryRequest).where(SummaryRequest.request_id == request_id)
    )
    return result.scalars().first()

async def get_summary_result(request_id: str, db: AsyncSession):
    result = await db.execute(
        select(SummaryResult).where(SummaryResult.request_id == request_id)
    )
    return result.scalars().first()

async def update_summary_request_status(request_id: str, status: str, summary_text: str = None, db: AsyncSession = None, error_message: str = None):
    summary_request = await get_summary_request(request_id, db)
    if summary_request:
        summary_request.status = status
        if status == "completed":
            summary_request.completed_at = func.now()
            # Create SummaryResult
            summary_result = SummaryResult(request_id=summary_request.request_id, summary_text=summary_text)
            db.add(summary_result)
        elif status == "failed":
            summary_request.completed_at = func.now()
            summary_request.summary_result.error_message = error_message  # Assuming one-to-one relationship


        await db.commit()
        await db.refresh(summary_request)
    else:
        print(f"Summary request with id {request_id} not found.")




# Dependency
async def get_session() -> AsyncSession:
    async_session = sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )
    async with async_session() as session:
        yield session

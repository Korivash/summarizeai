
import os
from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import APIKeyHeader
from dotenv import load_dotenv
from src.schemas import SummaryRequest, SummaryResponse, SummaryStatus
from src.tasks import summarize_text, process_audio
from src.database import create_db_and_tables, get_summary_request, update_summary_request_status, SummaryRequest as SummaryRequestDB
from sqlalchemy.ext.asyncio import AsyncSession
from src.database import get_session
import uuid

load_dotenv()

app = FastAPI()

# API Key Authentication
API_KEY = os.getenv("API_KEY")
API_KEY_NAME = "X-API-Key"
api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=True)

async def get_api_key(api_key_header: str = Depends(api_key_header)):
    if api_key_header == API_KEY:
        return api_key_header
    else:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid API Key")

@app.on_event("startup")
async def on_startup():
    await create_db_and_tables()


@app.post("/summarize", response_model=SummaryResponse, dependencies=[Depends(get_api_key)])
async def create_summary_request(summary_request: SummaryRequest, db: AsyncSession = Depends(get_session)):
    request_id = str(uuid.uuid4())

    # Basic input validation
    if not any([summary_request.url, summary_request.text, summary_request.audio_url, summary_request.audio_file]):
        raise HTTPException(status_code=400, detail="Must provide at least one of: url, text, audio_url, audio_file")

    # Store the summary request in the database
    db_summary_request = SummaryRequestDB(
        request_id=request_id,
        user_id=uuid.uuid4(),  # Replace with actual user authentication logic later
        input_url=summary_request.url,
        input_text=summary_request.text,
        input_audio_s3_key=summary_request.audio_file, # Temporarily store audio_file here
        summary_length=summary_request.summary_length,
        summary_focus=summary_request.summary_focus,
        status="pending",
    )
    db.add(db_summary_request)
    await db.commit()
    await db.refresh(db_summary_request)



    # Trigger Celery task based on input type
    if summary_request.text:
        summarize_text.delay(request_id, summary_request.text, summary_request.summary_length, summary_request.summary_focus)
    elif summary_request.url:
        # Download text from URL and then summarize
        # This part needs to be implemented in utils.py
        # For now, just return an error
        raise HTTPException(status_code=501, detail="URL summarization not yet implemented")
    elif summary_request.audio_url or summary_request.audio_file:
        # Process audio and then summarize
        process_audio.delay(request_id, summary_request.audio_url, summary_request.audio_file)
    else:
        raise HTTPException(status_code=400, detail="Invalid request")


    return SummaryResponse(request_id=request_id, status="pending")


@app.get("/summarize/{request_id}", response_model=SummaryStatus, dependencies=[Depends(get_api_key)])
async def get_summary_status(request_id: str, db: AsyncSession = Depends(get_session)):
    summary_request = await get_summary_request(request_id, db)
    if not summary_request:
        raise HTTPException(status_code=404, detail="Request not found")

    return SummaryStatus(request_id=summary_request.request_id, status=summary_request.status, result=summary_request.summary_result)

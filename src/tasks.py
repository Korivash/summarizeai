
import os
from celery import Celery
from dotenv import load_dotenv
from src.database import get_summary_result, update_summary_request_status
from src.database import get_session
import asyncio
from transformers import pipeline

load_dotenv()


CELERY_BROKER_URL = os.getenv("CELERY_BROKER_URL")
CELERY_RESULT_BACKEND = os.getenv("CELERY_RESULT_BACKEND")

celery = Celery("tasks", broker=CELERY_BROKER_URL, backend=CELERY_RESULT_BACKEND)

# Initialize summarization pipeline (Hugging Face Transformers)
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")


@celery.task(name="summarize_text")
def summarize_text(request_id: str, text: str, summary_length: str, summary_focus: str):
    try:
        # Perform summarization
        summary = summarizer(text, max_length=130, min_length=30, do_sample=False)[0]['summary_text'] #Example parameters

        #Update database with the summary
        async def update_db():
            db = get_session()
            try:
                await update_summary_request_status(request_id, "completed", summary, db)
            except Exception as e:
                print(f"Error updating database: {e}")
            finally:
                await db.close()

        asyncio.run(update_db())

    except Exception as e:
        # Handle summarization errors
        error_message = str(e)
        async def update_db_error():
            db = get_session()
            try:
                await update_summary_request_status(request_id, "failed", None, db, error_message=error_message)
            except Exception as e:
                print(f"Error updating database (error update): {e}")
            finally:
                await db.close()

        asyncio.run(update_db_error())


@celery.task(name="process_audio")
def process_audio(request_id: str, audio_url: str = None, audio_file: str = None):
    # Placeholder for audio processing logic
    # This is where you would integrate with Whisper or Google Cloud Speech-to-Text
    # and then call summarize_text with the transcribed text
    try:
        # In a real implementation:
        # 1. Download audio from URL or read from file (using audio_url or audio_file)
        # 2. Transcribe audio to text using Whisper or Google Cloud Speech-to-Text
        # 3. Call summarize_text with the transcribed text

        # For now, simulate transcription and summarization
        transcribed_text = "This is a placeholder for transcribed audio."
        summarize_text.delay(request_id, transcribed_text, "medium", "general") # Example

    except Exception as e:
        # Handle audio processing errors
        error_message = str(e)
        async def update_db_error():
            db = get_session()
            try:
                await update_summary_request_status(request_id, "failed", None, db, error_message=error_message)
            except Exception as e:
                print(f"Error updating database (audio error): {e}")
            finally:
                await db.close()

        asyncio.run(update_db_error())

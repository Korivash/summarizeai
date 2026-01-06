
from pydantic import BaseModel
from typing import Optional

class SummaryRequest(BaseModel):
    url: Optional[str] = None
    text: Optional[str] = None
    audio_url: Optional[str] = None
    audio_file: Optional[str] = None #Representing S3 key or similar
    summary_length: str # e.g., "short", "medium", "long"
    summary_focus: str

class SummaryResponse(BaseModel):
    request_id: str
    status: str

class SummaryStatus(BaseModel):
    request_id: str
    status: str
    result: Optional[str] = None

from pydantic import BaseModel
from typing import List, Optional

class ConceptRequest(BaseModel):
    concept: str

class ConceptResponse(BaseModel):
    concept: str
    script: str
    slides: List[str]
    video_path: Optional[str]
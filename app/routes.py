from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from app.schemas import ConceptRequest
from app.pipeline import runPipeline
import os


router = APIRouter()

@router.get("/")
async def root():
    return {"message": "Tejinder Singh's AI -> Manim Automation API is running"}

@router.post("/concept")
async def get_concept_video(request: ConceptRequest):
    """
    Run the pipeline and return the generated video as an MP4 file.
    """
    result = runPipeline(request.concept)

    video_path = result.get("video_path")
    if video_path and os.path.exists(video_path):
        return FileResponse(
            path=video_path,
            media_type="video/mp4",
            filename=f"{request.concept.replace(' ', '_')}.mp4"
        )
    else:
        raise HTTPException(status_code=500, detail="Video generation failed")
from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="AI to Manim Automation",
    description= "Tejinder Singh Hunjan's Prototype: Knowledge Graph -> AI -> Manim Automation",
    version="0.1.0"
)

app.include_router(router, prefix="/api")
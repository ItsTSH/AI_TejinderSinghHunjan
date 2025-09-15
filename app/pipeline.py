import os
from knowledgeGraph.knowledgeGraph import getConcept
from aiModule.generator import generateScript
from aiModule.formatter import formatSlides
from manimModules.anim_generator import generateAnimation

def runPipeline(concept: str):
    try:
        # Knowledge Graph 
        content = getConcept(concept)

        # AI Script Generation
        script = generateScript(content)

        # Slides Formatting
        slides = formatSlides(script)

        # Video Generation
        video_path = generateAnimation(script)

        return {
            "concept": concept,
            "script": script,
            "slides": slides,
            "video_path": video_path if os.path.exists(video_path) else None
        }
    except Exception as e:
        return {
            "concept": concept,
            "error": str(e),
            "script": None,
            "slides": [],
            "video_path": None
        }
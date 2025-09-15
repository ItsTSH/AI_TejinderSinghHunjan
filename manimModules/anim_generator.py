import os
from manim import tempconfig
from manim.__main__ import main

def generateAnimation(script: str, output_dir="storage/outputVideos", output_file="outputVideo.mp4"):
    """
    Render a simple Manim scene based on script and return the output path.
    """
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, output_file)

    try:
        with tempconfig({
            "output_file": output_path,
            "format": "mp4",
            "quality": "low_quality"
        }):
            template_path = os.path.join("manimModules", "templates", "basic_scene.py")
            main([template_path, "ConceptScene", "-qk"])

        if not os.path.exists(output_path):
            raise FileNotFoundError(f"Manim did not create {output_path}")

        return output_path

    except Exception as e:
        print("Manim error:", e)
        return None
    
def formatSlides(script: str) -> list:
    """Split narration script into slide-like bullet points"""
    slides = []
    for line in slides.split("\n"):
        if line.strip().startswith("-"):
            slides.append(line.strip("- ").strip())
    return slides
def generateScript(conceptData: dict) -> str:
    """Generate the narration script"""
    definition = conceptData.get("definition", "")
    key_points = conceptData.get("key_points", [])
    examples = conceptData.get("examples", [])

    script = f"{definition}\nKey Points:\n"
    for point in key_points:
        script += f" - {point}\n"
    script += "\nExamples:\n"
    for ex in examples:
        script += f" -{ex}\n"
    
    return script
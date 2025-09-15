# AI-Powered Knowledge Graph to Manim Animation Prototype

## Overview
This prototype demonstrates an **end-to-end pipeline** that converts educational concepts into animated videos using **AI-generated slides/scripts** and **Manim**. Users can request a concept, and the system automatically generates a **slideshow-style animation** for that concept.

Key features:
- Retrieve concept details from a **knowledge graph**.
- Generate slides and scripts dynamically.
- Convert content into a **Manim animation video**.
- FastAPI backend for API-based requests.

---

## Features

1. **Knowledge Graph**
   - Stores and organizes book content and technical concepts.
   - Supports retrieval of concept definition, key points, examples, and related concepts.

2. **AI Module**
   - Accepts a concept request (JSON) and retrieves relevant content from the knowledge graph.
   - Prepares a structured **script and slides** for animation.

3. **Manim Animation**
   - Automatically generates animated slides from the retrieved content.
   - Creates a **MP4 video** output.

4. **FastAPI Backend**
   - Exposes an endpoint to request video generation.
   - Returns the generated video file directly.

---

## Folder Structure

```
aiq-space-prototype/
│
├─ app/
│   ├─ main.py               # FastAPI app entrypoint
│   ├─ routes.py             # API endpoints
│   ├─ knowledgeGraph.py     # Mini knowledge graph (dict or NetworkX)
│   ├─ anim_generator.py     # Handles dynamic Manim animation creation
│   └─ runPipeline.py        # Orchestrates KG retrieval → animation
│
├─ manimModules/
│   └─ templates/
│       └─ basic_scene.py    # Template scene for Manim
│
├─ storage/
│   └─ outputVideos/         # Generated MP4 videos
│
├─ .env                     # API keys or environment variables (if any)
├─ requirements.txt         # Python dependencies
└─ README.md
```

---

## API Usage

**Endpoint:** `POST /concept/video`  

**Request Body:**
```json
{
    "concept": "GIS",
    "script": "Optional custom script",
    "slides": ["Optional list of slide texts"]
}
```

**Response:**  
Returns the generated MP4 video file.

---

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/aiq-space-prototype.git
cd aiq-space-prototype
```

2. Create a virtual environment and install dependencies:
```bash
python -m venv venv
source venv/Scripts/activate   # Windows
pip install -r requirements.txt
```

3. Ensure **Manim** is installed and configured:
```bash
pip install manim
```

4. Run the FastAPI server:
```bash
uvicorn app.main:app --reload
```

---

## Usage Example

Send a POST request using `curl` or Postman:

```bash
curl -X POST "http://127.0.0.1:8000/concept/video" \
-H "Content-Type: application/json" \
-d '{"concept": "GIS"}' --output GIS_video.mp4
```

The video will be saved locally as `GIS_video.mp4`.

---

## Notes

- The prototype currently uses a **mini knowledge graph** in Python (`knowledgeGraph.py`).
- The **Manim scene is dynamically generated** from the concept data.
- For quick prototyping, the graph can be a Python dictionary or a **NetworkX graph**.
- Ensure the `storage/outputVideos/` folder exists or the code will create it automatically.

---

## Dependencies

- Python 3.11+
- [FastAPI](https://fastapi.tiangolo.com/)
- [Manim Community Edition](https://www.manim.community/)
- [NetworkX](https://networkx.org/) (if using NetworkX-based KG)
- Uvicorn for FastAPI server
- Python-dotenv for environment variables


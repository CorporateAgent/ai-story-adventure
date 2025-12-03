from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel
from typing import Optional
import asyncio
from game_generator import generate_game_tree, get_image_for_prompt

app = FastAPI(title="Interactive Story Game")

# In-memory storage (for demo purposes)
# In production, use Redis or database
game_sessions = {}
image_cache = {}


class GameStartRequest(BaseModel):
    prompt: str


class GameChoiceRequest(BaseModel):
    session_id: str
    choice_index: int


class GameState(BaseModel):
    session_id: str
    turn: int
    narrative: str
    image_url: Optional[str]
    choices: list[str]
    is_complete: bool


@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Serve the main HTML page"""
    with open("static/index.html", "r") as f:
        return HTMLResponse(content=f.read())


@app.post("/api/start")
async def start_game(request: GameStartRequest):
    """
    Generate complete game tree and return initial state.
    """
    try:
        # Generate the complete game tree
        print(f"Generating game tree for: {request.prompt}")
        game_tree = await generate_game_tree(request.prompt)

        # Create session ID
        import uuid
        session_id = str(uuid.uuid4())

        # Store game tree in session
        game_sessions[session_id] = {
            "tree": game_tree,
            "current_path": [],  # Track choices made: [0, 2, 1, ...] (choice indices)
            "turn": 1
        }

        # Get initial state
        start_node = game_tree["start"]

        # Generate image for initial scene
        image_url = await get_image_for_prompt(start_node["image_prompt"], image_cache)

        return {
            "session_id": session_id,
            "title": game_tree.get("title", "Your Adventure"),
            "turn": 1,
            "narrative": start_node["narrative"],
            "image_url": image_url,
            "choices": [choice["text"] for choice in start_node.get("choices", [])],
            "is_complete": len(start_node.get("choices", [])) == 0
        }

    except Exception as e:
        print(f"Error starting game: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/choose")
async def make_choice(request: GameChoiceRequest):
    """
    Process user's choice and return next state.
    """
    try:
        # Get session
        if request.session_id not in game_sessions:
            raise HTTPException(status_code=404, detail="Game session not found")

        session = game_sessions[request.session_id]
        game_tree = session["tree"]
        current_path = session["current_path"]

        # Navigate to current node
        current_node = game_tree["start"]
        for choice_idx in current_path:
            current_node = current_node["choices"][choice_idx]["next"]

        # Validate choice
        if request.choice_index >= len(current_node.get("choices", [])):
            raise HTTPException(status_code=400, detail="Invalid choice index")

        # Move to next node
        current_path.append(request.choice_index)
        next_node = current_node["choices"][request.choice_index]["next"]
        session["turn"] += 1

        # Generate image for this scene
        image_url = await get_image_for_prompt(next_node["image_prompt"], image_cache)

        # Return new state
        return {
            "session_id": request.session_id,
            "turn": session["turn"],
            "narrative": next_node["narrative"],
            "image_url": image_url,
            "choices": [choice["text"] for choice in next_node.get("choices", [])],
            "is_complete": len(next_node.get("choices", [])) == 0
        }

    except HTTPException:
        raise
    except Exception as e:
        print(f"Error processing choice: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/restart")
async def restart_game(session_id: str):
    """
    Clear session and allow restart.
    """
    if session_id in game_sessions:
        del game_sessions[session_id]
    return {"success": True}


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "ok", "active_sessions": len(game_sessions)}


# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)

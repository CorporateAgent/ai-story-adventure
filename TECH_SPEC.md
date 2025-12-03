# AI Story Adventure - Technical Specification

## Overview
Interactive web game where users provide a story prompt, and AI generates a complete 5-turn branching narrative with AI-generated images. Built with FastAPI + OpenAI's latest models.

---

## Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Backend** | FastAPI 0.115.0 | REST API server |
| **Server** | Uvicorn 0.32.0 | ASGI server |
| **Frontend** | HTML/CSS/JS | Single-page app |
| **AI - Text** | o4-mini | Story generation (fastest OpenAI model) |
| **AI - Image** | gpt-image-1 | Scene visualization |
| **State** | In-memory sessions | Game state |

---

## Architecture

```
User Input → FastAPI Backend → o4-mini (generates full story tree)
                             → gpt-image-1 (generates scene images)
                             ↓
                    Store in session (no DB)
                             ↓
                    Frontend displays + user choices
```

### Game Tree Structure
- **3 choices** per decision point
- **5 turns** deep
- **243 possible endings** (3^5)
- **364 total nodes** (1+3+9+27+81+243)
- Generated once upfront, stored in session

---

## API Endpoints

### `POST /api/start`
Initialize game with user prompt
- **Input**: `{"prompt": "story idea"}`
- **Output**: Session ID, narrative, image URL, 3 choices
- **Time**: 10-20s (generates full tree + first image)

### `POST /api/choose`
Process user's choice
- **Input**: `{"session_id": "...", "choice_index": 0}`
- **Output**: Next narrative, new image, new choices
- **Time**: 3-5s (navigate tree + generate image)

### `GET /api/health`
Health check
- **Output**: `{"status": "ok", "active_sessions": N}`

---

## AI Models

### o4-mini (Story Generation)
- **Released**: April 2025
- **Config**: `temperature=0.85, max_tokens=16000, json output`
- **Why**: Fastest OpenAI reasoning model for creative tasks
- **Generates**: Complete story tree with all 364 nodes in one call

### gpt-image-1 (Image Generation)
- **Released**: April 2025
- **Config**: `size=1024x1024`
- **Why**: Faster than DALL-E 3, native multimodal model
- **Generates**: Scene images on-demand as user plays

---

## File Structure

```
ideation/
├── main.py              # FastAPI routes
├── game_generator.py    # AI integration
├── config.py            # Env config
├── requirements.txt     # Dependencies
├── .env                 # API keys
└── static/
    ├── index.html       # UI
    ├── style.css        # Styling
    └── script.js        # Game logic
```

---

## Running the App

### Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Set API key
echo "OPENAI_API_KEY=your-key" > .env

# Run server
python3 main.py
# or
uvicorn main:app --reload
```

### Change Port
```bash
# Method 1: Edit main.py line 154
uvicorn.run(app, host="0.0.0.0", port=8001)  # Change port

# Method 2: Run with custom port
uvicorn main:app --host 0.0.0.0 --port 3000
```

### Kill Ports
```bash
# Kill port 8000
lsof -ti:8000 | xargs kill -9

# Kill all Python processes
pkill -f "python3 main.py"
```

---

## Performance

| Endpoint | Time | What Happens |
|----------|------|--------------|
| `/api/start` | 10-20s | Generate 364-node tree + first image |
| `/api/choose` | 3-5s | Navigate tree + generate image |

**Bottlenecks:**
1. Initial story generation (large JSON output)
2. Image generation (one per scene)

**Optimizations:**
- Cache images by prompt
- Pre-generate all images in background (expensive)
- Reduce tree depth or branching factor

---

## Cost per Game

- **o4-mini**: ~$0.01-0.02 per game
- **gpt-image-1**: Variable (5-6 images)
- **Total**: Cost-efficient for demos

---

## Security Notes

⚠️ **Demo/Prototype - Not Production Ready**

Missing:
- Authentication
- Rate limiting
- Input validation
- CORS configuration
- Session encryption

For production: Add auth, rate limits, HTTPS, secrets management, content moderation.

---

## Future Enhancements

**Phase 2**: PostgreSQL, user accounts, save games
**Phase 3**: Share stories, social features, leaderboards
**Phase 4**: Voice narration (TTS), background music
**Phase 5**: Art style selection, genre templates, custom parameters

---

## Key Code Snippets

### Story Generation Prompt
```python
system_prompt = """Generate a complete story tree for a 5-turn game.
Keep narratives SHORT (2-3 sentences per node).
Return JSON with structure: {title, start: {narrative, image_prompt, choices: [...]}}
Continue nesting for 5 turns. Turn 5 has no choices."""
```

### Tree Navigation
```python
# Navigate to current node
current_node = game_tree["start"]
for choice_idx in session["current_path"]:
    current_node = current_node["choices"][choice_idx]["next"]

# Move to next
session["current_path"].append(choice_index)
next_node = current_node["choices"][choice_index]["next"]
```

### Image Caching
```python
async def get_image_for_prompt(prompt: str, cache: dict) -> str:
    if prompt not in cache:
        cache[prompt] = await generate_image(prompt)
    return cache[prompt]
```

---

## References

- [o4-mini Model](https://openai.com/index/introducing-o3-and-o4-mini/)
- [gpt-image-1 API](https://openai.com/index/image-generation-api/)
- [FastAPI Docs](https://fastapi.tiangolo.com/)

---

**Version**: 1.0
**Updated**: 2025-12-03
**Built with**: Claude Code

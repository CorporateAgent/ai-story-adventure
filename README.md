# AI Story Adventure Game

An interactive story game powered by GPT-4 and DALL-E 3, built with FastAPI and vanilla JavaScript.

## How It Works

1. User enters a story prompt (e.g., "A detective solving a mystery in space")
2. GPT-4 generates a complete 5-turn game tree with all possible story paths
3. DALL-E 3 generates images for each scene as the user plays
4. User makes choices and navigates through their unique story

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: HTML, CSS, Vanilla JavaScript
- **AI**: OpenAI o4-mini (story generation) + gpt-image-1 (image generation)
- **Storage**: In-memory sessions (no database needed)

## Setup Instructions

### 1. Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Mac/Linux
# or
venv\Scripts\activate  # On Windows

# Install requirements
pip install -r requirements.txt
```

### 2. Configure API Key

```bash
# Copy the example env file
cp .env.example .env

# Edit .env and add your OpenAI API key
# Get your key from: https://platform.openai.com/api-keys
```

Your `.env` file should look like:
```
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxx
```

### 3. Run the Application

```bash
python main.py
```

The app will start at: **http://localhost:8000**

## Project Structure

```
ideation/
├── main.py              # FastAPI app & routes
├── game_generator.py    # GPT & DALL-E integration
├── config.py            # Configuration loader
├── requirements.txt     # Python dependencies
├── .env                 # API keys (create this)
├── .env.example         # Example env file
├── static/
│   ├── index.html      # Frontend UI
│   ├── style.css       # Styling
│   └── script.js       # Game logic
└── README.md           # This file
```

## API Endpoints

- `GET /` - Serves the game UI
- `POST /api/start` - Generates game tree and starts new game
- `POST /api/choose` - Processes user choice and returns next state
- `POST /api/restart` - Clears session
- `GET /api/health` - Health check

## Cost Estimates

Per game session:
- **o4-mini**: ~$0.01-0.02 (story generation - faster than GPT-4o-mini)
- **gpt-image-1**: Variable based on token usage (latest image model)
- **Total**: Cost-efficient with faster generation times

## Demo Talking Points

When demoing this to your team, highlight:

1. **Rapid Development**: Built complete full-stack app with Claude Code
2. **AI Integration**: GPT for narrative + DALL-E for visuals
3. **Clean Architecture**: Separation of concerns (API, logic, UI)
4. **No Database Needed**: Session-based state for quick demos
5. **Extensibility**: Easy to add features (save games, share stories, etc.)

## Features to Showcase

- User-driven story prompts
- Dynamic narrative generation
- AI-generated scene images
- Multiple branching paths
- Clean, responsive UI
- Real-time progress tracking

## Potential Extensions

- Database for story persistence
- User accounts and saved games
- Share completed stories
- Different art styles for images
- Audio narration
- Multiplayer story voting
- Genre templates

## Troubleshooting

**Issue**: "Failed to start game"
- Check your OpenAI API key in `.env`
- Ensure you have API credits

**Issue**: "Image generation failed"
- Check your OpenAI API key has access to gpt-image-1
- Model uses GPT-4o's multimodal capabilities for faster generation

**Issue**: Rate limits
- OpenAI has rate limits (50 requests/min for tier 1)
- Add delays or caching if needed

## Resources

- [OpenAI Image Generation API Docs](https://platform.openai.com/docs/guides/images)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [DALL-E API Tutorial](https://realpython.com/generate-images-with-dalle-openai-api/)

---

Built with Claude Code as a demonstration project.

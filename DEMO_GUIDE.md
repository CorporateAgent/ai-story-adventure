# Claude Code Demo Guide

## Quick Start for Demo

```bash
# 1. Activate environment
source venv/bin/activate  # or `venv\Scripts\activate` on Windows

# 2. Set your API key
echo "OPENAI_API_KEY=your-key" > .env

# 3. Run the app
python3 main.py
```

**Open**: http://localhost:8001

## What Makes This Demo Great

### 1. **AI-Powered Story Generation**
- Uses **o4-mini** (OpenAI's fastest reasoning model released April 2025)
- Generates complete 5-turn story tree with ALL possible paths upfront
- User prompt drives the entire narrative

### 2. **Dynamic Image Generation**
- Uses **gpt-image-1** (OpenAI's latest multimodal image model)
- Generates unique scene images on-demand as users play
- Faster than DALL-E 3, powered by GPT-4o's multimodal capabilities

### 3. **Built Entirely with Claude Code**
- Full-stack app built in <2 hours
- Clean separation: FastAPI backend + vanilla JS frontend
- No complex build tools needed
- Production-ready architecture

## Demo Flow (5 minutes)

### Part 1: Show the Code (1 min)
Open in your IDE and walk through:
- `main.py` - Clean FastAPI routes
- `game_generator.py` - AI integration with o4-mini + gpt-image-1
- `static/` - Simple, responsive UI

### Part 2: Run the App (3 mins)
1. Enter a story prompt: *"A space detective solving a murder on Mars"*
2. Wait ~10-15 seconds for story generation
3. Show the generated image + narrative
4. Click through 2-3 choices to show branching paths
5. Highlight the smooth UX and real-time updates

### Part 3: Highlight Key Features (1 min)
- **No database needed** - Session-based state management
- **Complete game tree** - One API call generates all possible routes
- **On-demand images** - Generated as user explores
- **Extensible** - Easy to add features (save games, share stories, etc.)

## Key Talking Points

### "How fast can we build complex apps?"
- This full-stack AI app: ~1-2 hours with Claude Code
- Includes: Backend API, frontend UI, AI integration, image generation
- Production-ready architecture from day one

### "What's the AI stack?"
- **o4-mini** (April 2025) - Fastest OpenAI reasoning model
  - Lighter and faster than o3 for creative tasks
  - Perfect for real-time story generation

- **gpt-image-1** (April 2025) - Latest image generation model
  - Native multimodal model (not DALL-E)
  - Faster generation, better text rendering
  - Follows custom guidelines more faithfully

### "How does it work?"
1. User enters prompt → o4-mini generates complete story tree (JSON)
2. Frontend displays first scene → gpt-image-1 generates image
3. User clicks choice → Navigate pre-generated tree + new image
4. Repeat for 5 turns → Story concludes

### "What did Claude Code help with?"
- API endpoint design
- GPT prompt engineering for structured JSON output
- Image generation integration
- Frontend state management
- Error handling and UX polish

## Sample Story Prompts for Demo

**Quick demos (simpler to generate):**
- "A chef opening a restaurant in Tokyo"
- "A musician starting a band"
- "A detective solving a theft"

**Impressive demos (more complex):**
- "A space explorer discovering alien ruins on a distant planet"
- "A time traveler accidentally changing history"
- "A hacker infiltrating a megacorporation in a cyberpunk city"

## Architecture Highlights

```
User Input (prompt)
    ↓
FastAPI Backend
    ↓
o4-mini → Generate complete game tree (all 243 possible paths)
    ↓
Store in session (no DB)
    ↓
Frontend displays scene → gpt-image-1 generates image
    ↓
User makes choice → Navigate tree + generate new image
```

## Cost per Playthrough

- Story generation (o4-mini): ~$0.01-0.02
- Images (gpt-image-1): Variable based on tokens
- Total per complete game: Very cost-efficient

## Extensions You Could Demo

*"What if we wanted to..."*

1. **Save games** → Add PostgreSQL/MongoDB
2. **Share stories** → Add social sharing URLs
3. **Voice narration** → Integrate OpenAI TTS
4. **Multiplayer voting** → Add WebSocket for real-time choices
5. **Art styles** → Let users pick visual themes
6. **Export stories** → Generate PDF with images

## Troubleshooting During Demo

**If image generation seems slow:**
- "gpt-image-1 is generating high-quality images in real-time"
- Images are cached, so revisiting paths is instant

**If story generation takes time:**
- "o4-mini is generating the ENTIRE game tree - all 243 possible paths"
- This only happens once at the start

**If something breaks:**
- Check server logs: `tail -f nohup.out`
- Verify API key: `cat .env`
- Restart server: `python3 main.py`

## Resources for Follow-up

- [OpenAI o3 and o4-mini Models](https://openai.com/index/introducing-o3-and-o4-mini/)
- [gpt-image-1 Launch](https://openai.com/index/image-generation-api/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)

---

**Bottom Line**: Claude Code helped build a production-ready, AI-powered interactive story game in under 2 hours, showcasing the latest OpenAI models (o4-mini + gpt-image-1) with clean architecture and great UX.

import json
import asyncio
from openai import AsyncOpenAI
from config import OPENAI_API_KEY

client = AsyncOpenAI(api_key=OPENAI_API_KEY)

# Game tree schema - 3 choices per node, 5 levels deep
# Total nodes: 1 + 3 + 9 + 27 + 81 + 243 = 364 nodes (simplified to 5 turns max)

async def generate_game_tree(user_prompt: str) -> dict:
    """
    Generate complete game tree with all possible paths.
    Returns a nested structure where each node has narrative, choices, and image prompt.
    """

    system_prompt = """You are a creative interactive story generator.
Generate a complete story tree with ALL possible paths for a 5-turn adventure game.

IMPORTANT: Keep narratives SHORT (2-3 sentences max per node) to fit the complete tree in one response.

Return ONLY valid JSON with this exact structure:
{
  "title": "Story Title",
  "start": {
    "narrative": "Opening scene (2-3 sentences)",
    "image_prompt": "Detailed visual description for image generation",
    "choices": [
      {
        "text": "Choice A text",
        "next": {
          "narrative": "What happens next...",
          "image_prompt": "Visual description",
          "choices": [...]
        }
      },
      {
        "text": "Choice B text",
        "next": {...}
      },
      {
        "text": "Choice C text",
        "next": {...}
      }
    ]
  }
}

Continue nesting for 5 turns total. At turn 5, "choices" should be an empty array (game ends).
Keep each narrative SHORT and punchy."""

    user_message = f"""Create a complete 5-turn interactive story based on: "{user_prompt}"

Requirements:
- 3 distinct choices at each decision point
- Turn 5 ends the story (no more choices)
- Each narrative: 2-3 sentences ONLY
- Each image_prompt: vivid scene description for DALL-E
- Cover all possible paths (this will be ~120 total nodes)

Generate the COMPLETE game tree as JSON."""

    try:
        response = await client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.85,
            max_completion_tokens=16000,
            response_format={"type": "json_object"}
        )

        game_tree = json.loads(response.choices[0].message.content)
        return game_tree

    except Exception as e:
        print(f"Error generating game tree: {e}")
        return {
            "title": "Error",
            "start": {
                "narrative": "Failed to generate story. Please try again.",
                "image_prompt": "error screen",
                "choices": []
            }
        }


async def generate_image(prompt: str) -> str:
    """
    Generate image URL using DALL-E 3 based on scene description.
    Returns the image URL.
    """
    try:
        response = await client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size="1024x1024",
            quality="standard",
            n=1,
        )
        return response.data[0].url

    except Exception as e:
        print(f"Error generating image: {e}")
        # Return a placeholder or error image
        return "https://via.placeholder.com/1024x1024.png?text=Image+Generation+Failed"


async def generate_all_images_for_tree(game_tree: dict, cache: dict = None) -> dict:
    """
    Pre-generate ALL images for the entire game tree.
    This is expensive but creates a complete playable game upfront.

    Returns: dict mapping image_prompt -> image_url
    """
    if cache is None:
        cache = {}

    async def process_node(node):
        if "image_prompt" in node and node["image_prompt"] not in cache:
            print(f"Generating image for: {node['image_prompt'][:50]}...")
            cache[node["image_prompt"]] = await generate_image(node["image_prompt"])

        # Recursively process all choice branches
        if "choices" in node and node["choices"]:
            tasks = []
            for choice in node["choices"]:
                if "next" in choice:
                    tasks.append(process_node(choice["next"]))
            await asyncio.gather(*tasks)

    # Start from the root
    await process_node(game_tree["start"])
    return cache


# Simpler approach: Generate images on-demand as user plays
async def get_image_for_prompt(prompt: str, cache: dict) -> str:
    """
    Get or generate image for a prompt (with caching).
    """
    if prompt not in cache:
        cache[prompt] = await generate_image(prompt)
    return cache[prompt]

"""
Unit tests for AI model prompts and responses.
Run with: python test_ai_models.py
"""

import asyncio
import json
from game_generator import generate_game_tree, generate_image
import time


async def test_story_generation():
    """Test story generation with a simple prompt"""
    print("\n" + "="*60)
    print("TEST 1: Story Generation")
    print("="*60)

    prompt = "A detective solving a simple case"

    print(f"\n📝 Testing prompt: '{prompt}'")
    print("⏱️  Starting timer...")

    start_time = time.time()

    try:
        result = await generate_game_tree(prompt)

        elapsed = time.time() - start_time
        print(f"✅ SUCCESS in {elapsed:.2f} seconds")

        # Analyze the result
        print(f"\n📊 Analysis:")
        print(f"  - Title: {result.get('title', 'N/A')}")
        print(f"  - Has 'start' key: {bool(result.get('start'))}")

        if 'start' in result:
            start = result['start']
            print(f"  - Opening narrative length: {len(start.get('narrative', ''))} chars")
            print(f"  - Has image_prompt: {bool(start.get('image_prompt'))}")
            print(f"  - Number of choices: {len(start.get('choices', []))}")

            # Count total nodes
            def count_nodes(node):
                count = 1
                for choice in node.get('choices', []):
                    if 'next' in choice:
                        count += count_nodes(choice['next'])
                return count

            total_nodes = count_nodes(start)
            print(f"  - Total nodes in tree: {total_nodes}")

            # Show sample narrative
            print(f"\n📖 Sample narrative:")
            print(f"  {start.get('narrative', 'N/A')[:200]}...")

            # Show sample image prompt
            print(f"\n🎨 Sample image prompt:")
            print(f"  {start.get('image_prompt', 'N/A')[:150]}...")

        # Save full response for inspection
        with open('test_story_output.json', 'w') as f:
            json.dump(result, f, indent=2)
        print(f"\n💾 Full response saved to: test_story_output.json")

        return True

    except Exception as e:
        elapsed = time.time() - start_time
        print(f"❌ FAILED in {elapsed:.2f} seconds")
        print(f"Error: {e}")
        return False


async def test_image_generation():
    """Test image generation with a simple prompt"""
    print("\n" + "="*60)
    print("TEST 2: Image Generation")
    print("="*60)

    prompt = "A detective in a fedora examining clues in a dimly lit office, noir style, realistic"

    print(f"\n📝 Testing prompt:")
    print(f"  '{prompt}'")
    print("⏱️  Starting timer...")

    start_time = time.time()

    try:
        image_url = await generate_image(prompt)

        elapsed = time.time() - start_time
        print(f"✅ SUCCESS in {elapsed:.2f} seconds")

        print(f"\n📊 Analysis:")
        print(f"  - URL length: {len(image_url)} chars")
        print(f"  - Is placeholder: {'placeholder' in image_url}")
        print(f"  - Image URL: {image_url[:80]}...")

        return True

    except Exception as e:
        elapsed = time.time() - start_time
        print(f"❌ FAILED in {elapsed:.2f} seconds")
        print(f"Error: {e}")
        return False


async def test_simple_story():
    """Test with minimal complexity to isolate issues"""
    print("\n" + "="*60)
    print("TEST 3: Simple Story (3 turns, minimal)")
    print("="*60)

    # Temporarily modify the prompt to be simpler
    from openai import AsyncOpenAI
    from config import OPENAI_API_KEY

    client = AsyncOpenAI(api_key=OPENAI_API_KEY)

    simple_prompt = """Create a VERY SHORT 3-turn story tree in JSON format:

{
  "title": "Test Story",
  "start": {
    "narrative": "You are here.",
    "image_prompt": "A simple scene",
    "choices": [
      {"text": "Go left", "next": {"narrative": "You went left.", "image_prompt": "Left scene", "choices": []}},
      {"text": "Go right", "next": {"narrative": "You went right.", "image_prompt": "Right scene", "choices": []}}
    ]
  }
}

Make it about: A person choosing a path"""

    print("⏱️  Starting timer...")
    start_time = time.time()

    try:
        response = await client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a JSON generator. Return ONLY valid JSON."},
                {"role": "user", "content": simple_prompt}
            ],
            temperature=0.7,
            max_completion_tokens=1000,
            response_format={"type": "json_object"}
        )

        elapsed = time.time() - start_time
        result = json.loads(response.choices[0].message.content)

        print(f"✅ SUCCESS in {elapsed:.2f} seconds")
        print(f"\n📊 Token usage:")
        print(f"  - Input tokens: {response.usage.prompt_tokens}")
        print(f"  - Output tokens: {response.usage.completion_tokens}")
        print(f"  - Total tokens: {response.usage.total_tokens}")

        print(f"\n📖 Generated story:")
        print(json.dumps(result, indent=2)[:500] + "...")

        return True

    except Exception as e:
        elapsed = time.time() - start_time
        print(f"❌ FAILED in {elapsed:.2f} seconds")
        print(f"Error: {e}")
        return False


async def main():
    """Run all tests"""
    print("\n" + "🧪 "* 20)
    print("AI MODEL UNIT TESTS")
    print("🧪 " * 20)

    results = []

    # Test 1: Simple story (fastest)
    results.append(("Simple Story Test", await test_simple_story()))

    # Test 2: Image generation
    results.append(("Image Generation", await test_image_generation()))

    # Test 3: Full story generation (slowest)
    results.append(("Full Story Generation", await test_story_generation()))

    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)

    for name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {name}")

    total = len(results)
    passed = sum(1 for _, p in results if p)

    print(f"\nTotal: {passed}/{total} tests passed")

    if passed == total:
        print("\n🎉 All tests passed!")
    else:
        print("\n⚠️  Some tests failed. Check output above.")


if __name__ == "__main__":
    asyncio.run(main())

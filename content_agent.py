
import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "gemma3:1b"


def generate_content(
    platform,
    product,
    audience,
    tone,
    key_points
):
    prompt = f"""
You are a professional marketing content assistant.

Create marketing content using the information below.

Platform or content type: {platform}
Product or service: {product}
Target audience: {audience}
Writing tone: {tone}
Important information to include: {key_points}

Instructions:
- Create original, engaging content.
- Match the style to the selected platform.
- Keep the message clear and easy to understand.
- Include a relevant call to action when appropriate.
- Use relevant hashtags for social media posts.
- Do not invent product features, prices, statistics,
  customer reviews, discounts, or business achievements.
- Only use facts provided in the information above.
- If information is missing, do not make it up.
- Return the finished content only.
"""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False
            },
            timeout=180
        )

        response.raise_for_status()

        result = response.json()
        return result.get("response", "").strip()

    except requests.exceptions.ConnectionError:
        return "Error: Ollama is not running. Please start Ollama."

    except requests.exceptions.Timeout:
        return "Error: The AI took too long to respond. Please try again."

    except requests.exceptions.RequestException as error:
        return f"Error connecting to Ollama: {error}"

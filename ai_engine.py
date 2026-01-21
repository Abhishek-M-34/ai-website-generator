import os
import json
from groq import Groq
from dotenv import load_dotenv

# Load the key from .env
load_dotenv()

# Initialize the Groq client
client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

def generate_site_structure(user_prompt):
    """
    Takes a user prompt (e.g., "portfolio for a photographer")
    and returns a clean JSON object defining the site structure.
    """
    
    # This system prompt tells the AI exactly how to behave.
    # It forces the AI to pick from our specific components.
    system_instruction = """
    You are an expert website architect.
    You must output strictly valid JSON. No markdown, no conversational text.
    
    Your goal is to build a website structure based on the user's request using ONLY these components:
    1. "navbar" (keys: links)
    2. "hero" (keys: title, subtitle, cta_text)
    3. "features" (keys: feature_list with title, description)
    4. "footer" (keys: copyright_text)

    Return a JSON object with a "theme" (light/dark) and a "components" list.
    """

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": system_instruction,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                }
            ],
            model="llama-3.1-8b-instant",
            response_format={"type": "json_object"}, # Crucial: Forces JSON output
        )

        # Extract the content
        return chat_completion.choices[0].message.content

    except Exception as e:
        return json.dumps({"error": str(e)})

# --- Simple Test Block ---
# This runs only if you run this file directly, to check if it works.
if __name__ == "__main__":
    print("Testing AI connection...")
    test_response = generate_site_structure("Create a portfolio for a data scientist named Abhishek")
    print("\nAI Response:\n")
    print(test_response)
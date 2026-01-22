import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def generate_site_structure(user_prompt, logo_url=None, hero_url=None):
    
    system_instruction = """
    You are a website architect. Build a portfolio website JSON structure based on the user's request.
    
    CRITICAL RULES:
    1. **Logo:** If the user provides a name, extract the First Name to use as a text logo (fallback).
    2. **Experience Section:** ONLY include this if the user mentions job history or internships. If not, omit it.
    3. **Structure:** The website MUST have these specific IDs for navigation to work: 'home', 'skills', 'experience' (optional), 'projects', 'about'.
    
    OUTPUT FORMAT (Strict JSON):
    {
      "theme": "light" or "dark",
      "first_name": "Extracted Name",
      "components": [
        {
          "type": "navbar", 
          "links": ["Home", "Skills", "Experience", "Projects", "About"] (Remove Experience if not applicable)
        },
        {
          "type": "hero", 
          "id": "home", 
          "title": "...", 
          "subtitle": "..."
        },
        {
          "type": "skills", 
          "id": "skills", 
          "title": "My Skills", 
          "items": ["Python", "SQL", ...]
        },
        {
          "type": "experience", 
          "id": "experience", 
          "title": "Experience", 
          "items": [{"role": "...", "company": "...", "desc": "..."}]
        } (OPTIONAL),
        {
          "type": "projects", 
          "id": "projects", 
          "title": "Projects", 
          "items": [{"title": "...", "desc": "..."}]
        },
        {
          "type": "about", 
          "id": "about", 
          "title": "About Me", 
          "content": "..."
        },
        {
          "type": "footer", 
          "copyright": "© 2026 [Name]"
        }
      ]
    }
    """

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": user_prompt}
            ],
            model="llama-3.1-8b-instant",
            response_format={"type": "json_object"},
        )

        data = json.loads(chat_completion.choices[0].message.content)

        # Inject File URLs (If they exist)
        for comp in data.get('components', []):
            if comp['type'] == 'hero' and hero_url:
                comp['background_image'] = hero_url
            if comp['type'] == 'navbar' and logo_url:
                comp['logo_image'] = logo_url # Explicit image URL
        
        return data

    except Exception as e:
        return {"error": str(e)}
from flask import Flask, render_template, request, jsonify
import json
from ai_engine import generate_site_structure

app = Flask(__name__)

# 1. The Home Page
@app.route('/')
def index():
    return render_template('index.html')

# 2. The Generation Logic
@app.route('/generate', methods=['POST'])
def generate():
    user_prompt = request.form.get('prompt')
    
    if not user_prompt:
        return "Please enter a prompt!", 400

    # Call the AI Engine
    try:
        print(f"Generating site for: {user_prompt}")
        ai_response_json = generate_site_structure(user_prompt)
        
        # Parse the JSON string into a Python Dictionary
        site_data = json.loads(ai_response_json)
        
        # Render the 'preview.html' with the dynamic data
        return render_template(
            'preview.html', 
            theme=site_data.get('theme', 'light'),
            components=site_data.get('components', [])
        )

    except json.JSONDecodeError:
        return "Error: The AI returned invalid JSON. Please try again."
    except Exception as e:
        return f"An error occurred: {str(e)}"

# Run the app
if __name__ == '__main__':
    app.run(debug=True, port=5000)
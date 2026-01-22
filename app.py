from flask import Flask, render_template, request, jsonify
import json
from ai_engine import generate_site_structure

app = Flask(__name__)

# 1. The Home Page
@app.route('/')
def index():
    return render_template('index.html')

# ... imports remain the same ...

@app.route('/generate', methods=['POST'])
def generate():
    # 1. Get data from the JavaScript fetch request
    data = request.get_json()
    user_prompt = data.get('prompt')
    
    if not user_prompt:
        return jsonify({"error": "Please enter a prompt!"}), 400

    try:
        print(f"Generating site for: {user_prompt}")
        ai_response_json = generate_site_structure(user_prompt)
        site_data = json.loads(ai_response_json)
        
        # 2. Render the HTML to a string (don't return it yet)
        html_content = render_template(
            'preview.html', 
            theme=site_data.get('theme', 'light'),
            components=site_data.get('components', [])
        )
        
        # 3. Send back JSON containing the generated HTML
        return jsonify({
            "html": html_content,
            "theme": site_data.get('theme', 'light')
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Run the app
if __name__ == '__main__':
    app.run(debug=True, port=5000)
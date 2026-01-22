import os
import traceback
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
from pymongo import MongoClient
import gridfs
from bson.objectid import ObjectId
from ai_engine import generate_site_structure

app = Flask(__name__)

print("\n⚡ VERSION 5.0 - NO DB HISTORY MODE ⚡\n")

# --- DB CONNECTION (Only for storing images) ---
try:
    MONGO_URI = os.environ.get("MONGO_URI", "mongodb://localhost:27017/")
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=2000)
    db = client["ai_portfolio_db"]
    fs = gridfs.GridFS(db)
    print("✅ Database Connected (For Images)")
except:
    print("⚠️ DB Connection Failed (Images won't save)")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/file/<file_id>')
def get_file(file_id):
    try:
        grid_out = fs.get(ObjectId(file_id))
        return send_file(grid_out, mimetype=grid_out.content_type, download_name=grid_out.filename)
    except:
        return "File not found", 404

@app.route('/generate', methods=['POST'])
def generate():
    try:
        prompt = request.form.get('prompt')
        if not prompt: return jsonify({"error": "Prompt required"}), 400

        # 1. Handle Uploads
        logo_url, hero_url = None, None
        
        # Save Logo
        if 'logo_file' in request.files:
            f = request.files['logo_file']
            if f.filename:
                try:
                    fid = fs.put(f, filename=secure_filename(f.filename), content_type=f.content_type)
                    logo_url = f"/file/{str(fid)}"
                except: pass

        # Save Hero
        if 'hero_file' in request.files:
            f = request.files['hero_file']
            if f.filename:
                try:
                    fid = fs.put(f, filename=secure_filename(f.filename), content_type=f.content_type)
                    hero_url = f"/file/{str(fid)}"
                except: pass

        # 2. Generate JSON (The AI Part)
        print(f"🎨 Generating site for: {prompt}")
        site_data = generate_site_structure(prompt, logo_url, hero_url)
        
        # CHECK: Did AI return an error?
        if "error" in site_data:
            return jsonify(site_data), 400

        # 3. DB SAVE REMOVED (To stop the crash)
        # We are skipping the history logic to get you unblocked.

        # 4. Render
        html = render_template('preview.html', data=site_data)
        return jsonify({"html": html})

    except Exception as e:
        print("❌ CRITICAL ERROR TRACEBACK:")
        # This will print the EXACT line number in your terminal if it fails again
        traceback.print_exc() 
        return jsonify({"error": f"Critical Error: {str(e)}"}), 500

if __name__ == '__main__':
    # Using Port 5004 to force a fresh start
    app.run(debug=True, port=5004)
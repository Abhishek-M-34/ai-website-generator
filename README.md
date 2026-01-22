# AI-Powered Website Generator 🚀

An intelligent web application that generates fully functional, styled websites from natural language text prompts. Built with **Flask** and **Llama 3** (via Groq API).

## 🌟 Features
* **Natural Language to UI:** Converts prompts like "Portfolio for a photographer" into code.
* **Structured AI Generation:** Uses JSON-enforced output to ensure reliable, breakage-free HTML assembly.
* **Component Architecture:** Intelligently selects and populates modular components (Hero, Navbar, Features, Footer).
* **Dynamic Styling:** Supports Light/Dark themes based on AI context.
* **High Performance:** Uses Groq's LPU inference engine for near-instant generation.

## 🛠️ Tech Stack
* **Backend:** Python, Flask
* **AI Model:** Llama 3 (via Groq API)
* **Frontend:** HTML5, CSS3, Jinja2 Templates (No complex build tools required)
* **Data Structure:** JSON

## ⚙️ Architecture
Instead of generating raw, potentially broken HTML, this system uses a **Structured Generation** approach:
1.  **User Prompt** → Sent to Llama 3 with a strict JSON Schema.
2.  **AI Decision** → Returns a JSON object defining the component order and content.
3.  **Flask Assembler** → Parses JSON and maps data to pre-built Jinja2 templates.
4.  **Final Render** → Returns a clean, responsive HTML page.

## 🚀 How to Run Locally

### 1. Clone the repository
```bash
git clone [https://github.com/Abhishek-M-34/ai-website-generator.git](https://github.com/Abhishek-M-34/ai-website-generator.git)
cd ai-website-generator

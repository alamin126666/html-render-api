from flask import Flask, request, jsonify
from playwright.sync_api import sync_playwright
import os
import base64
import uuid

app = Flask(__name__)

MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "✅ HTML Render API is running!",
        "developer": "@FAHIM_TRADER1"
    })

@app.route("/ping", methods=["GET"])
def ping():
    return jsonify({"ping": "pong"})

@app.route("/render", methods=["POST"])
def render():
    try:
        data = request.json

        if not data or "html" not in data:
            return jsonify({"error": "No HTML provided"}), 400

        html_content = data.get("html")

        if len(html_content.encode("utf-8")) > MAX_FILE_SIZE:
            return jsonify({"error": "File too large (max 100MB)"}), 400

        temp_filename = f"temp_{uuid.uuid4().hex}.html"
        temp_path = os.path.abspath(temp_filename)

        with open(temp_path, "w", encoding="utf-8") as f:
            f.write(html_content)

        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()
                page.goto(f"file://{temp_path}")

                try:
                    page.wait_for_load_state("networkidle", timeout=30000)
                except:
                    pass

                page.evaluate("""() => {
                    const scripts = document.querySelectorAll('script');
                    scripts.forEach(s => {
                        const content = s.innerText || '';
                        if (
                            content.length > 8000 &&
                            (
                                content.includes('eval(') ||
                                content.includes('atob(') ||
                                /^[a-zA-Z0-9+/=]{1000,}/m.test(content)
                            )
                        ) {
                            s.remove();
                        }
                    });

                    const allElements = document.querySelectorAll('div, span, pre');
                    allElements.forEach(el => {
                        if (el.style.display === 'none' && el.innerText.length > 10000) {
                            el.remove();
                        }
                    });
                }""")

                content = page.content()
                browser.close()

        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

        encoded = base64.b64encode(content.encode("utf-8")).decode("utf-8")
        return jsonify({"html": encoded, "status": "success"})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

from flask import Flask, request, jsonify, send_from_directory
import os

try:
    from backend.routes.chat import chat_route
except ImportError:
    from routes.chat import chat_route

# Serve frontend from the 'frontend' directory at the root level
frontend_folder = os.path.join(os.path.dirname(__file__), '..', 'frontend')
app = Flask(__name__, static_folder=frontend_folder, static_url_path='/')

app.register_blueprint(chat_route)

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

if __name__ == "__main__":
    # Use PORT from environment or 8080 (standard for Cloud Run)
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=True)

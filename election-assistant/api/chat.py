from flask import Flask, request, jsonify
import sys
import os

# Add project root to sys.path to allow importing backend modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.services.election_service import get_response

app = Flask(__name__)

@app.route('/api/chat', methods=['POST', 'GET'])
def chat_route():
    if request.method == 'GET':
        return jsonify({"status": "Vercel API running"})
        
    data = request.get_json(silent=True) or {}
    user_input = data.get("message", "")
    
    if not user_input:
        return jsonify({"response": ["Please enter a valid message."]})

    try:
        response = get_response(user_input)
        return jsonify({"response": response})
    except Exception as e:
        return jsonify({"response": [f"Server error: {str(e)}"]}), 500

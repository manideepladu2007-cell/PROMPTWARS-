from flask import Blueprint, request, jsonify
from services.election_service import get_response
from time import time

chat_route = Blueprint('chat', __name__)

request_log = {}

def is_rate_limited(ip):
    now = time()
    window = 10  # seconds
    limit = 10   # requests
    history = request_log.get(ip, [])
    history = [t for t in history if now - t < window]
    if len(history) >= limit:
        return True
    history.append(now)
    request_log[ip] = history
    return False

@chat_route.route('/chat', methods=['POST'])
def chat():
    ip = request.remote_addr
    if is_rate_limited(ip):
        return jsonify({"response": ["🤖 Too many requests. Please slow down."]}), 429

    try:
        data = request.get_json()
        user_input = data.get("message", "") if data else ""
        
        if not user_input:
            return jsonify({"response": ["Please enter a valid message."]})

        response = get_response(user_input)
        return jsonify({"response": response})
    except Exception as e:
        return jsonify({"response": ["Something went wrong. Please try again."]}), 500

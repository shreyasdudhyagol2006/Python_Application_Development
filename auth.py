
from functools import wraps
from flask import request, jsonify

API_KEY = "mysecret123"


def require_api_key(func):
    @wraps(func)
    def decorated(*args, **kwargs):

        key = request.headers.get("X-API-Key")

        if key != API_KEY:
            return jsonify({
                "error": "Invalid API key"
            }), 401

        return func(*args, **kwargs)

    return decorated

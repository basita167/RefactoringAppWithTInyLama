from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)

# Allow frontend requests
CORS(app)

# Ollama configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "tinyllama"

@app.route('/refactor', methods=['POST'])
def refactor_code():

    try:

        # Receive JSON from frontend
        data = request.get_json()
        print(data)
        input_code = data.get("code", "")

        if not input_code.strip():

            return jsonify({
                "success": False,
                "response": "No code provided."
            })

        # Prompt for TinyLlama
        prompt = f"""
Refactor the given code
ONLY return the refactored code.
Code:
{input_code}
"""

        # Send request to Ollama
        response = requests.post(

            OLLAMA_URL,

            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False
            }
        )

        # Parse Ollama response
        result = response.json()

        refactored_code = result.get("response", "")

        # Send response back to frontend
        return jsonify({

            "success": True,
            "response": refactored_code
        })

    except Exception as e:

        return jsonify({

            "success": False,
            "response": str(e)
        })


if __name__ == '__main__':

    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )

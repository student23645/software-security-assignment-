from flask import Flask, request, jsonify
from pydantic import BaseModel, ValidationError
import base64
import json

app = Flask(__name__)

class TaskData(BaseModel):
    title: str
    completed: bool
    description: str | None = None

@app.route('/unpack', methods=['POST'])
def unpack_data():
    """Secure endpoint - Fixed Insecure Deserialization"""
    try:
        data = request.form.get('data')
        if not data:
            return jsonify({"error": "Missing 'data' field"}), 400

        decoded_bytes = base64.b64decode(data)
        json_data = json.loads(decoded_bytes)
        validated_data = TaskData(**json_data)

        return jsonify({
            "message": "Data processed safely",
            "data": validated_data.model_dump()
        }), 200

    except Exception as e:
        return jsonify({"error": "Invalid input"}), 400

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000)
# ================================================
# vulnerable.py
# Purpose: Demonstrate Insecure Deserialization Vulnerability
# ================================================

from flask import Flask, request
import pickle
import base64

app = Flask(__name__)

@app.route('/unpack', methods=['POST'])
def unpack_data():
    """
    ⚠️ VULNERABLE ENDPOINT - DO NOT USE IN PRODUCTION
    
    Critical Security Flaw:
    Uses pickle.loads() on untrusted user input → Remote Code Execution (RCE)
    CWE-502: Deserialization of Untrusted Data
    """
    try:
        # Get data from POST request
        data = request.form['data']
        
        # Decode Base64
        decoded_data = base64.b64decode(data)
        
        # === HIGHLY DANGEROUS LINE ===
        # pickle can execute arbitrary code during deserialization
        reconstituted_object = pickle.loads(decoded_data)
        
        return "Object deserialised successfully!", 200
    
    except Exception as e:
        return f"Error: {str(e)}", 400


# For running directly
if __name__ == '__main__':
    print("🚨 WARNING: Starting VULNERABLE Flask Application!")
    print("This app is intentionally insecure for demonstration purposes.")
    app.run(debug=True, host='0.0.0.0', port=5001)
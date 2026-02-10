import os
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return "Sentinel Cloud Listener is Active!", 200

@app.route('/webhook', methods=['POST'])
def webhook():
    # force=True tells Flask to read the data as JSON 
    # even if TradingView sends it as "text/plain"
    data = request.get_json(force=True, silent=True)
    
    # If that fails, try reading raw data
    if not data:
        try:
            import json
            data = json.loads(request.data)
        except:
            data = {"error": "Could not parse JSON"}

    print(f"🚨 SIGNAL RECEIVED: {data}", flush=True)
    return jsonify({"status": "success"}), 200

if __name__ == '__main__':
    app.run()

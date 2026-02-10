import os
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return "Sentinel Listener is Awake!", 200

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    print(f"🚨 ALERT: {data}", flush=True)
    # TODO: Save 'data' to a database here so Sentinel can read it later
    return jsonify({"status": "success"}), 200

if __name__ == '__main__':
    app.run()
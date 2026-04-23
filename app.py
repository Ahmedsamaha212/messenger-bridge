from flask import Flask, request
import requests

app = Flask(__name__)

# بياناتك جاهزة 100%
TOKEN = "8674925700:AAH3LyEiJO8bDR5-KJGjY3e_pyVUJJVq-20"
CHAT_ID = "7383683471"

@app.route('/')
def home():
    return "Bridge is Running! ✅", 200

@app.route('/messenger_bridge', methods=['POST'])
def bridge():
    try:
        data = request.json
        msg = data.get("message", "")
        if msg:
            text = f"📩 **رسالة جديدة من ماسنجر:**\n\n{msg}"
            url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
            requests.post(url, json={"chat_id": CHAT_ID, "text": text, "parse_mode": "Markdown"})
        return "OK", 200
    except:
        return "Error", 500

if __name__ == "__main__":
    app.run()

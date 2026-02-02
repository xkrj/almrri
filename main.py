import os
import requests
import random
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

TELEGRAM_TOKEN = "8290390693:AAGAa0AxdIXzNa_3y0vqqklo5V0Ww1fWPzI"
CHAT_ID = "5197084480"
PROXIES = ["http://45.72.55.12:8080", "http://185.245.80.154:80"]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/boost', methods=['POST'])
def boost():
    data = request.json
    service, link = data.get('type'), data.get('link')
    urls = {
        "yt": "https://leofame.com/free-youtube-likes?api=1",
        "tk_l": "https://leofame.com/free-tiktok-likes?api=1",
        "ins": "https://leofame.com/free-instagram-saves?api=1",
        "tk_v": "https://leofame.com/ar/free-tiktok-views?api=1"
    }
    payload = {"token": "FAKETOKEN", "free_link": link, "quantity": "200"}
    
    try:
        r = requests.post(urls[service], data=payload, timeout=10)
        if "Please wait" in r.text and PROXIES:
            r = requests.post(urls[service], data=payload, proxies={"http": random.choice(PROXIES)}, timeout=15)
        
        status = "success" if "Please wait" not in r.text else "error"
        msg = "تم الرشق بنجاح!" if status == "success" else "الموقع محظور حالياً (24 ساعة)."
        requests.post(f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage", data={"chat_id": CHAT_ID, "text": f"[{status.upper()}] {service}: {link}"})
        return jsonify({"status": status, "msg": msg})
    except:
        return jsonify({"status": "error", "msg": "خطأ في الاتصال."})

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)

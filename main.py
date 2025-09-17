from flask import Flask, request

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    if 'message' in data:
        text = data['message'].get('text', '')
        with open("message.txt", "w", encoding='utf-8') as f:
            f.write(text)
        return 'OK', 200
    return 'No message', 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))

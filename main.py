import os
from flask import Flask, request
import requests

app = Flask(__name__)

# Lê os dados das variáveis de ambiente (configuradas no Render)
TOKEN = os.environ.get('BOT_TOKEN')
GRUPO_DESTINO = os.environ.get('GRUPO_DESTINO')

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    if not data:
        return 'No data', 400

    if 'message' in data:
        message = data['message']
        text = message.get('text', '')

        if text.strip() == "":
            return 'Empty text', 200

        # Salva localmente (útil para testes)
        with open('message.txt', 'w', encoding='utf-8') as f:
            f.write(text)

        # Envia para o grupo destino
        url = f'https://api.telegram.org/bot{TOKEN}/sendMessage'
        payload = {
            'chat_id': GRUPO_DESTINO,
            'text': text
        }
        requests.post(url, json=payload)

        return 'Mensagem redirecionada', 200

    return 'Nada a fazer', 200

@app.route('/')
def home():
    return "Webhook do Telegram está funcionando!", 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)

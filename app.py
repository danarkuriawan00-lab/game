from flask import Flask, request, jsonify, render_template
import random

app = Flask(__name__)
secret_number = random.randint(1, 10)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/tebak', methods=['POST'])
def tebak():
    guess = int(request.json['angka'])
    if guess == secret_number:
        return jsonify(pesan="Selamat! Tebakanmu benar!")
    else:
        return jsonify(pesan="Salah! Coba lagi.")

if __name__ == '__main__':
    app.run(debug=True)
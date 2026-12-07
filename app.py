from flask import Flask, jsonify, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/saldo')
def calcular_saldo():
    entradas = 1500.00
    saidas = 200.00
    saldo = entradas - saidas
    return jsonify({"entradas": entradas, "saidas": saidas, "saldo_atual": saldo, "status": "sucesso"})

if __name__ == '__main__':
    app.run(debug=True)
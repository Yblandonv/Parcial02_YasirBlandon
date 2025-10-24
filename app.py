from flask import Flask, jsonify

app = Flask(__name__)

def calcular_factorial(n):
    if n == 0 or n == 1:
        return 1
    factorial = 1
    for i in range(2, n + 1):
        factorial *= i
    return factorial

@app.route('/numero/<int:n>', methods=['GET'])
def procesar_numero(n):
    factorial = calcular_factorial(n)
    etiqueta = "par" if n % 2 == 0 else "impar"

    respuesta = {
        "numero_recibido": n,
        "factorial": factorial,
        "etiqueta": etiqueta
    }
    return jsonify(respuesta)

if __name__ == '__main__':
    app.run(debug=True)

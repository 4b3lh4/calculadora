import requests
from flask import Flask, render_template, request

# Cria a aplicação Flask
app = Flask(__name__)

# Página principal
@app.route('/', methods=['GET', 'POST'])

def calcular():

    resultado = ''
    etapas = ''

    # Verifica se o formulário foi enviado
    if request.method == 'POST':

        # Obtém os números digitados
        num1 = float(request.form['num1'])
        num2 = float(request.form['num2'])
        operacao = request.form['operacao']

        # Operação de adição
        if operacao == '+':

            resultado = num1 + num2
            etapas = f'{num1} + {num2} = {resultado}'

        # Operação de subtração
        elif operacao == '-':

            resultado = num1 - num2
            etapas = f'{num1} - {num2} = {resultado}'

        # Operação de multiplicação
        elif operacao == '*':

            resultado = num1 * num2
            etapas = f'{num1} * {num2} = {resultado}'

        # Operação de divisão
        elif operacao == '/':

            resultado = num1 / num2
            etapas = f'{num1} / {num2} = {resultado}'

    # Retorna a página HTML
    return render_template(
        'index.html',
        resultado=resultado,
        etapas=etapas
    )

# Executa o servidor
if __name__ == '__main__':
    app.run(debug=True)
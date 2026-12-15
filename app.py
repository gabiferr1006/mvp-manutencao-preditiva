from pathlib import Path
import math

import joblib
import pandas as pd
from flask import Flask, jsonify, request, render_template

# Cria a aplicação Flask
app = Flask(__name__)

# Carrega o modelo treinado
PASTA_PROJETO = Path(__file__).resolve().parent
modelo = joblib.load(PASTA_PROJETO / "modelo_manutencao.pkl")

# Atributos utilizados no treinamento
COLUNAS = [
    "Type",
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]",
]

# Limites ilustrativos para validar os dados recebidos
LIMITES = {
    "Type": (0, 2),
    "Air temperature [K]": (290, 310),
    "Process temperature [K]": (300, 320),
    "Rotational speed [rpm]": (1000, 3000),
    "Torque [Nm]": (0, 100),
    "Tool wear [min]": (0, 300),
}


@app.route("/")
def inicio():
    """Exibe a página inicial."""
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def prever():
    """Recebe os dados da máquina e retorna a classificação."""

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Envie os dados em formato JSON."}), 400

    if set(dados.keys()) != set(COLUNAS):
        return jsonify({"erro": "Informe exatamente os seis atributos."}), 400

    # Verifica se os valores estão dentro dos limites definidos
    for coluna, (minimo, maximo) in LIMITES.items():
        valor = dados[coluna]

        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            return jsonify({"erro": f"Valor inválido para {coluna}."}), 400

        if not math.isfinite(valor) or not minimo <= valor <= maximo:
            return jsonify({
                "erro": f"{coluna} deve estar entre {minimo} e {maximo}."
            }), 400

    if dados["Type"] not in (0, 1, 2):
        return jsonify({"erro": "Tipo de produto inválido."}), 400

    # Organiza os dados para o modelo
    entrada = pd.DataFrame([dados], columns=COLUNAS)

    # Executa a previsão
    resultado = int(modelo.predict(entrada)[0])

    classificacao = "Falha" if resultado == 1 else "Sem falha"

    return jsonify({
        "previsao": resultado,
        "classificacao": classificacao
    })


if __name__ == "__main__":
    app.run(debug=False)

from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import recall_score

# Arquivos utilizados no teste
PASTA_PROJETO = Path(__file__).resolve().parent
ARQUIVO_MODELO = PASTA_PROJETO / "modelo_manutencao.pkl"
ARQUIVO_TESTE = PASTA_PROJETO / "dados_teste.csv"

# Critério mínimo de qualidade
RECALL_MINIMO = 0.70


def test_desempenho_modelo():
    """Verifica se o modelo identifica pelo menos 70% das falhas."""

    # Carrega o modelo e os dados reservados para teste
    modelo = joblib.load(ARQUIVO_MODELO)
    dados = pd.read_csv(ARQUIVO_TESTE)

    # Separa as entradas da resposta correta
    X = dados.drop(columns=["Machine failure"])
    y = dados["Machine failure"]

    # Faz as previsões
    previsoes = modelo.predict(X)

    # Calcula o recall
    recall = recall_score(y, previsoes)

    print(f"\nRecall obtido: {recall:.2%}")
    print(f"Recall mínimo: {RECALL_MINIMO:.0%}")

    # Aprova ou reprova o modelo
    assert recall >= RECALL_MINIMO, (
        f"Modelo reprovado! Recall de {recall:.2%}, "
        f"abaixo do mínimo de {RECALL_MINIMO:.0%}."
    )
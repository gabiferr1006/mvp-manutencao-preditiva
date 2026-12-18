# MVP – Manutenção Preditiva

**Aluna:** Gabriela Souza  
**Curso:** Especialização em Engenharia de Software – PUC-Rio  
**Disciplina:** Teste e Qualidade de Software

## 1. Sobre o projeto

Este MVP foi desenvolvido para aplicar conceitos de Machine Learning e qualidade de software em um problema de classificação de falhas de máquinas.

Escolhi o tema de manutenção preditiva pela relação com minha atuação profissional em Qualidade no setor ferroviário, onde a identificação e prevenção de falhas são importantes para a confiabilidade dos sistemas.

O objetivo é construir um modelo capaz de classificar dados operacionais de máquinas em duas categorias:

- **0:** Sem falha
- **1:** Falha

## 2. Dataset

Foi utilizado o **AI4I 2020 Predictive Maintenance Dataset**, disponibilizado pelo UCI Machine Learning Repository.

O conjunto contém 10.000 registros sintéticos, com informações de temperatura, rotação, torque, desgaste e tipo de produto.

A variável utilizada para classificação é `Machine failure`.

## 3. Tecnologias utilizadas

- Python
- Pandas
- Scikit-learn
- Flask
- HTML e JavaScript
- Joblib
- PyTest
- Google Colab

## 4. Desenvolvimento do modelo

O treinamento foi realizado no Google Colab.

Foram aplicadas as seguintes etapas:

1. Carregamento dos dados por URL.
2. Análise exploratória.
3. Preparação dos atributos.
4. Separação entre treino e teste.
5. Normalização e padronização.
6. Treinamento de KNN, Árvore de Classificação, Naive Bayes e SVM.
7. Validação cruzada.
8. Otimização de hiperparâmetros.
9. Avaliação e comparação dos resultados.
10. Exportação do modelo.

A Árvore de Classificação apresentou o melhor desempenho na comparação inicial e foi selecionada para otimização.

### Resultados finais

| Métrica | Resultado |
|---|---:|
| Acurácia | 98,6% |
| Recall | 75,0% |
| Precisão | 82,3% |
| F1-score | 78,5% |

O modelo identificou corretamente 51 das 68 falhas presentes no conjunto de teste.

## 5. Aplicação Full Stack

A aplicação utiliza Flask no back-end e HTML com JavaScript no front-end.

O usuário informa seis atributos operacionais da máquina e solicita uma previsão.

O back-end carrega o modelo previamente treinado e retorna uma classificação, apresentada na interface.

### Como executar

No terminal, dentro da pasta do projeto, instale as dependências:

`py -m pip install flask pandas scikit-learn==1.6.1 joblib pytest`

Depois execute:

`py app.py`

Abra no navegador:

http://127.0.0.1:5000

## 6. Teste automatizado

Foi implementado um teste com PyTest para verificar o desempenho mínimo do modelo.

O critério definido foi:

**Recall mínimo: 70%**

Para executar:

`py -m pytest test_modelo.py -v -s`

O modelo apresentou recall de 75%, atendendo ao critério estabelecido.

Esse teste permite identificar uma possível redução de desempenho caso o modelo seja substituído.

## 7. Segurança e proteção dos dados

O dataset utilizado é sintético e não contém informações confidenciais da Wabtec.

Caso a solução fosse aplicada a dados reais, seria necessário considerar:

- Remoção ou anonimização de identificadores pessoais e informações sensíveis.
- Controle de acesso aos dados e aos modelos.
- Validação dos valores recebidos pela aplicação.
- Proteção dos registros operacionais e logs.
- Restrição do acesso aos arquivos utilizados no treinamento.
- Avaliação de riscos antes de utilizar as previsões em decisões operacionais.

Arquivos de modelos serializados devem ser carregados apenas de fontes confiáveis.

## 8. Limitações e conclusão

O modelo foi desenvolvido para fins acadêmicos e utiliza dados sintéticos de equipamentos industriais.

Apesar dos resultados obtidos, ele ainda apresenta falsos negativos e não foi validado para utilização em equipamentos ferroviários reais.

A aplicação demonstra a integração entre Machine Learning, desenvolvimento Full Stack e testes automatizados.

O principal aprendizado foi compreender que não basta desenvolver um modelo que faça previsões. Também é necessário avaliar seu desempenho, estabelecer critérios de qualidade e verificar se os resultados são adequados ao contexto de aplicação.

## 9. Vídeo de apresentação

A demonstração do MVP apresenta o treinamento do modelo,
a aplicação Full Stack funcionando e o teste automatizado com PyTest.

**[Assistir à apresentação do MVP no YouTube](https://youtu.be/jdWHAk7bvNs)**

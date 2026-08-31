# prever-peso-peixe
Previsão do peso de peixes com Machine Learning (Árvore de Decisão e Floresta Aleatória), em Python.

---

## Após conclusão do curso - Intro to Machine Learning, decidi colocar os conhecimento que adquiri em prática:
<img width="4800" height="2960" alt="Samuel Ferreira - Intro to Machine Learning" src="https://github.com/user-attachments/assets/fc864013-768d-47f7-8e7a-1f226291412d" />

---

## Sobre o projeto: ##

Utilizando o dataset - Fish Market, disponível na plataforma Kaggle, pude construir na prática modelos que preveem o peso de um peixe de acordo com suas características: comprimento vertical, comprimento diagonal, commprimento cruzado, altura e largura do peixe. Os Modelos preditivos selecionados foram: 

- Árvore da Decisão;
- Floresta Aleatória.

---


## Como Funciona:

Primeiramente, no modelo de árvore de decisão, é realizado o carregamento dos dados com **Pandas** e a importação das bibliotecas necessárias. Após isso, é necessário definir a seleção de características (features) e o alvo (peso). Com isso em mãos (ou codado), é feita a divisão dos dados de treino e validação (`val_X`, `val_y`, `train_X` e `train_y`) com o propósito de treinar o modelo para reconhecer padrões e relações entre as características do peixe e seu peso.

Logo após isso, é realizado o ajuste na quantidade de folhas, evitando **overfitting** e **underfitting**. É realizado o cálculo referente ao erro médio absoluto (**MAE**), sua aplicação é indispensável, pois tem o dever de calcular o erro das previsões em relação aos valores reais e auxilia na escolha da melhor quantidade de folhas para uma árvore de decisão.

Como é possível visualizar no código, há uma verificação automática que elimina a necessidade de examinar manualmente a melhor quantidade de folhas que uma árvore deve ter. Por fim, o terminal anuncia algumas estatísticas referentes ao dataset que está sendo utilizado e as características do erro médio absoluto. Logo após, ele retorna uma sequência de perguntas a fim de adivinhar/prever o peso do seu peixe com base nas características dele.

Portanto, o modelo de florestas aleatórias segue um comportamento diferente. Nela, não é necessário definir manualmente a quantidade de folhas que cada árvore deverá ter. Assim como no modelo explicado anteriormente, realizamos o cálculo do erro médio absoluto e a divisão entre os dados de treino e validação, treinamos o modelo para posteriormente aplicar o método e realizar a previsão.

### Tecnologias: 

- Python;
- Pandas;
- skicit-learn.

---

## Estrutura do Repositório

```text
├── DerivacaoNumerica.py       # Script com as 3 variações de Diferenças (Progressiva, Regressiva, Central)
├── FuncaoSimpson.py           # Script com a Regra de Simpson 1/3 Composta (n = 30)
├── README.md     
└── RegraTrapezio.py           # Script com a Regra dos Trapézios Composta (n = 30)


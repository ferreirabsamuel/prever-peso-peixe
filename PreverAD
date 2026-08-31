import pandas as pd
from sklearn.tree import DecisionTreeRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

fish_data = pd.read_csv("Fish.csv")
print(fish_data.describe())

features = ["Length1", "Length2", "Length3", "Height", "Width"]
X =  fish_data[features]
y = fish_data["Weight"]

train_X, val_X, train_y, val_y = train_test_split (X, y,random_state=1)

fish_model = DecisionTreeRegressor(random_state=1)
fish_model.fit(train_X, train_y)

val_predictions = fish_model.predict(val_X)
val_mae = mean_absolute_error(val_predictions, val_y)

print("\nCálculo do erro médio absoluto de validação sem especificar a quantidade máxima de folhas: ", val_mae,"\n")


def get_mae ():
    model = DecisionTreeRegressor(max_leaf_nodes = max_leaf_nodes, random_state=1)
    model.fit(train_X, train_y)
    preds_val = model.predict(val_X)
    mae = mean_absolute_error(val_y, preds_val)
    return mae

melhor_folha = None
menor_erro = None

for max_leaf_nodes in [5, 25, 50, 100, 250]:
    my_mae = get_mae()
    print("Número máximo de folhas: {:3}\t Erro Médio Absoluto: {:.3f}".format(max_leaf_nodes, my_mae))

    if menor_erro is None or my_mae < menor_erro:
        menor_erro = my_mae
        melhor_folhas = max_leaf_nodes

print("\nA melhor quantidade de folhas é: {} (Erro Médio Absoluto {:.3f})".format(melhor_folhas, menor_erro))

final_model = DecisionTreeRegressor(max_leaf_nodes = melhor_folhas, random_state=1)
final_model.fit(X,y)

print("\nDigite as medidas do peixe para prever o peso")
print("-"*46)

comprimento1 = float(input("\nInsira o comprimento vertical (Length1) em cm: "))
comprimento2 = float(input("Insira o comprimento diagonal (Length2) em cm: "))
comprimento3 = float(input("Insira o comprimento cruzado (Length3) em cm: "))
altura = float(input("Insira a altura do peixe (Height) em cm: "))
largura = float(input("Largura do peixe (Width) em cm: "))

new_fish = pd.DataFrame([[comprimento1, comprimento2, comprimento3, altura, largura]], columns = features)
peso_previsto = final_model.predict(new_fish)[0]

print("\nPeso previsto para esse peixe é: {:.3f}".format(peso_previsto))

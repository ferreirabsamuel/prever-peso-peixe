import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

fish_data = pd.read_csv("Fish.csv")
print(fish_data.describe())

features = ["Length1", "Length2", "Length3", "Height", "Width"]
X =  fish_data[features]
y = fish_data["Weight"]

train_X, val_X, train_y, val_y = train_test_split (X, y,random_state=1)

rf_model = RandomForestRegressor(random_state=1)
rf_model.fit(train_X, train_y)

rf_preds = rf_model.predict(val_X)
rf_val_mae = mean_absolute_error(val_y, rf_preds)

print("\nO erro médio absoluto é de {:.3f}".format(rf_val_mae))

final_model = RandomForestRegressor(random_state=1)
final_model.fit(X, y)

comprimento1 = float(input("\nInsira o comprimento vertical (Length1) em cm: "))
comprimento2 = float(input("Insira o comprimento diagonal (Length2) em cm: "))
comprimento3 = float(input("Insira o comprimento cruzado (Length3) em cm: "))
altura = float(input("Insira a altura do peixe (Height) em cm: "))
largura = float(input("Largura do peixe (Width) em cm: "))

new_fish = pd.DataFrame([[comprimento1, comprimento2, comprimento3, altura, largura]], columns = features)
peso_previsto = final_model.predict(new_fish)[0]

print("\nPeso previsto para esse peixe é: {:.3f}".format(peso_previsto))

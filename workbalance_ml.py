# workbalance_ml.py
# Script principal do projeto WorkBalance AI - Global Solution FIAP

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# 1. Carregar dados simulados de bem-estar
dados = pd.read_csv("dados_bem_estar.csv")  # colunas: humor, sono, cansaco, sobrecarga, risco

# Separar features (X) e rótulo (y)
X = dados[["humor", "sono", "cansaco", "sobrecarga"]]
y = dados["risco"]  # 0 = baixo, 1 = moderado, 2 = alto

# 2. Separar dados em treino e teste
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. Treinar modelo de classificação
modelo = RandomForestClassifier(random_state=42)
modelo.fit(X_train, y_train)

print("Acurácia no teste:", modelo.score(X_test, y_test))

# 4. Coletar dados de um novo usuário via terminal
print("\n=== Check-in WorkBalance AI ===")
humor = int(input("De 1 a 5, como está seu humor hoje? "))
sono = int(input("Quantas horas você dormiu na última noite? "))
cansaco = int(input("De 1 a 5, qual seu nível de cansaço? "))
sobrecarga = int(input("De 1 a 5, quanto você se sente sobrecarregado(a)? "))

novo = pd.DataFrame(
    [[humor, sono, cansaco, sobrecarga]],
    columns=["humor", "sono", "cansaco", "sobrecarga"]
)

pred = modelo.predict(novo)[0]

if pred == 0:
    msg = "Risco BAIXO de estresse. Continue cuidando bem de você! 🙂"
elif pred == 1:
    msg = "Risco MODERADO de estresse. Que tal fazer uma pausa e organizar melhor sua rotina? ⚠️"
else:
    msg = "Risco ALTO de estresse. Procure desacelerar e, se possível, conversar com alguém de confiança. ❤️"

print("\nClassificação de risco:", pred)
print(msg)

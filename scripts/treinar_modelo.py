from __future__ import annotations

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split


def main() -> None:
    np.random.seed(42)
    total_registros = 1000

    data = pd.DataFrame(
        {
            "idade": np.random.randint(25, 90, total_registros),
            "frequencia_cardiaca": np.random.randint(55, 140, total_registros),
            "spo2": np.random.randint(85, 100, total_registros),
            "pressao_sistolica": np.random.randint(95, 180, total_registros),
            "carga_sistema": np.round(np.random.uniform(0.1, 1.0, total_registros), 2),
            "disponibilidade_recursos": np.round(np.random.uniform(0.1, 1.0, total_registros), 2),
        }
    )

    score = (
        (data["idade"] > 60).astype(int)
        + (data["frequencia_cardiaca"] > 105).astype(int)
        + (data["spo2"] < 93).astype(int)
        + (data["pressao_sistolica"] > 145).astype(int)
        + (data["carga_sistema"] > 0.70).astype(int)
        + (data["disponibilidade_recursos"] < 0.45).astype(int)
    )
    ruido = np.random.binomial(1, 0.08, total_registros)
    data["pico_risco"] = ((score >= 3) | (ruido == 1)).astype(int)

    features = [
        "idade",
        "frequencia_cardiaca",
        "spo2",
        "pressao_sistolica",
        "carga_sistema",
        "disponibilidade_recursos",
    ]
    x_train, x_test, y_train, y_test = train_test_split(
        data[features], data["pico_risco"], test_size=0.25, random_state=42, stratify=data["pico_risco"]
    )

    model = RandomForestClassifier(n_estimators=120, max_depth=6, random_state=42)
    model.fit(x_train, y_train)

    y_pred = model.predict(x_test)
    print(f"Acuracia: {accuracy_score(y_test, y_pred):.4f}")
    print("Matriz de confusao:")
    print(confusion_matrix(y_test, y_pred))
    print("Relatorio de classificacao:")
    print(classification_report(y_test, y_pred))

    Path("models").mkdir(exist_ok=True)
    Path("data").mkdir(exist_ok=True)
    joblib.dump(model, "models/modelo_pico_risco.joblib")
    data.to_csv("data/base_sintetica_cardioia.csv", index=False)
    print("Modelo salvo em models/modelo_pico_risco.joblib")


if __name__ == "__main__":
    main()

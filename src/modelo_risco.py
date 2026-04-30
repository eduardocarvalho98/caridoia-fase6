from __future__ import annotations

from pathlib import Path
from typing import Dict, List

import joblib
import pandas as pd


FEATURES: List[str] = [
    "idade",
    "frequencia_cardiaca",
    "spo2",
    "pressao_sistolica",
    "carga_sistema",
    "disponibilidade_recursos",
]


def classificar_risco(probabilidade: float) -> str:
    if probabilidade >= 0.70:
        return "alto"
    if probabilidade >= 0.40:
        return "moderado"
    return "baixo"


def carregar_modelo(caminho_modelo: str = "models/modelo_pico_risco.joblib"):
    caminho = Path(caminho_modelo)
    if not caminho.exists():
        raise FileNotFoundError(
            "Modelo nao encontrado. Execute o notebook notebooks/01_modelo_preditivo_cardioia.ipynb antes do sistema multiagente."
        )
    return joblib.load(caminho)


def prever_risco(paciente: Dict[str, float], caminho_modelo: str = "models/modelo_pico_risco.joblib") -> Dict[str, object]:
    modelo = carregar_modelo(caminho_modelo)
    dados = pd.DataFrame([{feature: float(paciente[feature]) for feature in FEATURES}])
    probabilidade = float(modelo.predict_proba(dados)[0][1])

    return {
        "probabilidade": round(probabilidade, 4),
        "classificacao": classificar_risco(probabilidade),
        "features_utilizadas": FEATURES,
    }

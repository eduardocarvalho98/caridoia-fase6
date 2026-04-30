from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List


def consultar_protocolos(classificacao: str, caminho: str = "data/protocolos.json") -> Dict[str, object]:
    protocolos_path = Path(caminho)
    dados = json.loads(protocolos_path.read_text(encoding="utf-8"))

    for item in dados:
        if item["classificacao"] == classificacao:
            return item

    return {
        "classificacao": classificacao,
        "faixa_probabilidade": "nao definida",
        "protocolos": ["Classificacao nao encontrada na base simulada de protocolos."],
    }


def listar_protocolos(classificacao: str) -> List[str]:
    return consultar_protocolos(classificacao)["protocolos"]

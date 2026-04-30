from __future__ import annotations

import json

from modelo_risco import prever_risco
from protocolos import consultar_protocolos


def executar_demo_local():
    paciente = {
        "idade": 68,
        "frequencia_cardiaca": 118,
        "spo2": 91,
        "pressao_sistolica": 155,
        "carga_sistema": 0.82,
        "disponibilidade_recursos": 0.35,
    }

    risco = prever_risco(paciente)
    protocolos = consultar_protocolos(risco["classificacao"])

    saida = {
        "entrada_paciente": paciente,
        "probabilidade_prevista": risco["probabilidade"],
        "classificacao_risco": risco["classificacao"],
        "protocolos_sugeridos": protocolos["protocolos"],
        "justificativa": "Fluxo local equivalente ao pipeline: paciente -> risco -> protocolos -> resposta final.",
    }
    print(json.dumps(saida, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    executar_demo_local()

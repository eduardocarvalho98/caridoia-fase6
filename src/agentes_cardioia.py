from __future__ import annotations

import asyncio
import json
from typing import Dict, List

from agents import Agent, Runner, function_tool
from pydantic import BaseModel, Field

from modelo_risco import prever_risco
from protocolos import consultar_protocolos


class ResultadoFinal(BaseModel):
    probabilidade_prevista: float = Field(ge=0, le=1)
    classificacao_risco: str
    protocolos_sugeridos: List[str]
    justificativa: str


@function_tool
def ferramenta_prever_risco(paciente_json: str) -> Dict[str, object]:
    paciente = json.loads(paciente_json)
    return prever_risco(paciente)


@function_tool
def ferramenta_consultar_protocolos(classificacao: str) -> Dict[str, object]:
    return consultar_protocolos(classificacao)


agente_analista_risco = Agent(
    name="Agente Analista de Risco",
    instructions=(
        "Receba dados clinicos simulados de um paciente, use a tool de predicao "
        "e retorne probabilidade e classificacao de risco."
    ),
    tools=[ferramenta_prever_risco],
)

agente_protocolos = Agent(
    name="Agente Especialista em Protocolos",
    instructions=(
        "Receba uma classificacao de risco e consulte a base simulada de protocolos. "
        "Retorne apenas protocolos coerentes com a classificacao informada."
    ),
    tools=[ferramenta_consultar_protocolos],
)

agente_orquestrador = Agent(
    name="Agente Orquestrador CardioIA",
    instructions=(
        "Coordene o atendimento multiagente. Primeiro encaminhe os dados ao Agente Analista de Risco. "
        "Depois encaminhe a classificacao ao Agente Especialista em Protocolos. "
        "Finalize com uma saida estruturada contendo probabilidade prevista, classificacao, protocolos e justificativa."
    ),
    handoffs=[agente_analista_risco, agente_protocolos],
    output_type=ResultadoFinal,
)


async def executar_fluxo(paciente: Dict[str, float]) -> ResultadoFinal:
    mensagem = (
        "Execute o fluxo completo para este paciente simulado. "
        f"Dados do paciente em JSON: {json.dumps(paciente, ensure_ascii=False)}"
    )
    resultado = await Runner.run(agente_orquestrador, mensagem)
    return resultado.final_output


if __name__ == "__main__":
    paciente_exemplo = {
        "idade": 68,
        "frequencia_cardiaca": 118,
        "spo2": 91,
        "pressao_sistolica": 155,
        "carga_sistema": 0.82,
        "disponibilidade_recursos": 0.35,
    }
    saida = asyncio.run(executar_fluxo(paciente_exemplo))
    print(saida.model_dump_json(indent=2))

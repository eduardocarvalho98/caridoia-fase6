# Sistema Preditivo Multiagente para Eventos Cardiacos

## Diagrama simplificado

```mermaid
flowchart LR
    A[Dados do novo paciente] --> B[Agente Orquestrador]
    B --> C[Agente Analista de Risco]
    C --> D[Modelo ML pico_risco]
    D --> C
    C --> B
    B --> E[Agente Especialista em Protocolos]
    E --> F[Base simulada de protocolos]
    F --> E
    E --> B
    B --> G[Resposta final estruturada]
```

## Papel dos agentes

O Agente Orquestrador coordena o fluxo principal do sistema. Ele recebe os dados do paciente, encaminha a analise ao agente de risco, aciona o agente de protocolos e organiza a resposta final.

O Agente Analista de Risco consulta o modelo de Machine Learning treinado no notebook. Sua funcao e retornar a probabilidade prevista de pico de risco cardiaco e a classificacao em baixo, moderado ou alto.

O Agente Especialista em Protocolos consulta uma base simulada de protocolos medicos. Ele recebe a classificacao de risco e retorna recomendacoes coerentes com esse nivel.

## Uso de handoffs e tools

Os handoffs foram usados para representar a passagem de responsabilidade entre agentes. O orquestrador encaminha a tarefa para o agente de risco e, depois, para o agente de protocolos.

As tools foram usadas para permitir que os agentes executem funcoes externas: uma tool consulta o modelo preditivo salvo em disco e outra tool consulta a base de protocolos simulados.

## Exemplo de entrada

```json
{
  "idade": 68,
  "frequencia_cardiaca": 118,
  "spo2": 91,
  "pressao_sistolica": 155,
  "carga_sistema": 0.82,
  "disponibilidade_recursos": 0.35
}
```

## Exemplo de saida

```json
{
  "probabilidade_prevista": 0.82,
  "classificacao_risco": "alto",
  "protocolos_sugeridos": [
    "Acionar protocolo de prioridade para avaliacao imediata.",
    "Encaminhar para suporte assistencial conforme recursos disponiveis.",
    "Registrar alerta critico e recomendar acompanhamento continuo."
  ],
  "justificativa": "A classificacao foi definida pela probabilidade prevista pelo modelo e cruzada com a base simulada de protocolos."
}
```

## Observacao final

O sistema e uma simulacao academica. Ele demonstra a integracao entre modelo preditivo, agentes especializados, handoffs, tools, historico de mensagens e validacao de saida, mas nao possui finalidade clinica real.

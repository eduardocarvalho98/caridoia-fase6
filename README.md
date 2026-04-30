# CardioIA Fase 6 - Sistema Preditivo Multiagente

Projeto academico para a Fase 6 da CardioIA. A proposta e sair da interacao apenas conversacional e demonstrar um pipeline simples de inteligencia preditiva orientada a risco.

## Integrantes

- Jhonatan Salles - RM 554190

## Objetivo

Desenvolver um sistema capaz de prever pico de risco cardiaco em dados clinicos simulados e integrar essa predicao a uma arquitetura multiagente com agentes especializados.

## Estrutura

```text
cardioia-fase6/
  data/protocolos.json
  docs/relatorio_pdf_base.md
  notebooks/01_modelo_preditivo_cardioia.ipynb
  scripts/treinar_modelo.py
  src/agentes_cardioia.py
  src/demo_sem_api.py
  src/modelo_risco.py
  src/protocolos.py
  requirements.txt
```

## Agentes

- Agente Analista de Risco: consulta o modelo preditivo e gera probabilidade e classificacao.
- Agente Especialista em Protocolos: consulta a base simulada de protocolos conforme o risco.
- Agente Orquestrador: coordena o fluxo entre os agentes usando handoffs e gera a resposta final.

## Como executar

1. Crie e ative um ambiente Python.

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Execute o notebook `notebooks/01_modelo_preditivo_cardioia.ipynb` para gerar o arquivo `models/modelo_pico_risco.joblib`.

Opcao local equivalente ao notebook:

```bash
python scripts/treinar_modelo.py
```

3. Para testar o fluxo sem API externa:

```bash
python src/demo_sem_api.py
```

Saida validada no ambiente local:

```json
{
  "probabilidade_prevista": 0.992,
  "classificacao_risco": "alto",
  "protocolos_sugeridos": [
    "Acionar protocolo de prioridade para avaliacao imediata.",
    "Encaminhar para suporte assistencial conforme recursos disponiveis.",
    "Registrar alerta critico e recomendar acompanhamento continuo."
  ]
}
```

4. Para executar com OpenAI Agents SDK:

```bash
set OPENAI_API_KEY=sua_chave_aqui
python src/agentes_cardioia.py
```

## Exemplo de saida esperada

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

## Video

Sugestao de roteiro rapido: apresentar o objetivo, abrir o notebook executado, mostrar a acuracia, demonstrar `src/demo_sem_api.py` e explicar a arquitetura multiagente em `docs/resumo_entrega.md`.

## Observacao

Este projeto usa dados sinteticos e protocolos simulados apenas para fins academicos. Nao deve ser utilizado como ferramenta medica real.

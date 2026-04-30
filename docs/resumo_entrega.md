# Resumo da Entrega - CardioIA Fase 6

## O que foi entregue

Este projeto apresenta um pipeline academico de inteligencia preditiva para apoio a triagem cardiaca simulada. A solucao gera uma base sintetica de pacientes, treina um modelo de Machine Learning para prever pico de risco cardiaco e integra essa previsao a uma arquitetura multiagente com consulta a protocolos simulados.

## Principais componentes

- `notebooks/01_modelo_preditivo_cardioia.ipynb`: notebook executado com geracao da base, treino, avaliacao, salvamento do modelo e teste de previsao.
- `scripts/treinar_modelo.py`: alternativa local para treinar o modelo sem depender do notebook.
- `src/modelo_risco.py`: carrega o modelo salvo e retorna probabilidade e classificacao de risco.
- `src/protocolos.py`: consulta a base de protocolos por classificacao de risco.
- `src/demo_sem_api.py`: demonstra o fluxo completo localmente, sem chave de API.
- `src/agentes_cardioia.py`: implementa a arquitetura multiagente com orquestrador, agente de risco e agente de protocolos.
- `data/protocolos.json`: base simulada de recomendacoes.

## Resultado validado

O notebook foi executado com sucesso e gerou os arquivos:

- `models/modelo_pico_risco.joblib`
- `data/base_sintetica_cardioia.csv`

Metricas obtidas no teste do notebook:

- Acuracia: `0.8320`
- Classe 0: precision `0.78`, recall `0.90`, f1-score `0.83`
- Classe 1: precision `0.89`, recall `0.77`, f1-score `0.83`

Exemplo validado no fluxo local:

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

## Como demonstrar rapidamente

1. Abrir e mostrar que o notebook `notebooks/01_modelo_preditivo_cardioia.ipynb` foi executado.
2. Mostrar o arquivo `models/modelo_pico_risco.joblib` gerado.
3. Rodar o demo local:

```powershell
.venv\Scripts\python.exe src\demo_sem_api.py
```

4. Explicar que a versao com agentes usa `OPENAI_API_KEY`, mas o fluxo essencial tambem funciona sem API externa pelo demo local.

## Texto curto para apresentar

O CardioIA Fase 6 demonstra uma evolucao de um chatbot simples para um pipeline preditivo orientado por agentes. Primeiro, o notebook cria uma base sintetica de pacientes e treina um modelo Random Forest para prever pico de risco cardiaco. Depois, o sistema classifica o risco em baixo, moderado ou alto e consulta protocolos simulados. A arquitetura multiagente separa responsabilidades entre analise de risco, consulta de protocolos e orquestracao da resposta final. O projeto nao tem finalidade clinica real, mas demonstra o ciclo completo de dados, modelo, persistencia, inferencia e integracao com agentes.

## Limitacoes

Os dados e protocolos sao simulados, sem validacao clinica. A proposta e academica e serve para demonstrar arquitetura, Machine Learning aplicado e integracao multiagente.
# CardioIA Fase 6 - Sistema Preditivo Multiagente 🫀🤖

Projeto academico desenvolvido para a Fase 6 da CardioIA. A proposta e demonstrar a evolucao de uma solucao apenas conversacional para um pipeline preditivo orientado por dados, capaz de estimar risco cardiaco em pacientes simulados e acionar recomendacoes por meio de uma arquitetura multiagente.

O sistema usa dados sinteticos, um modelo de Machine Learning supervisionado e uma base simulada de protocolos para representar um fluxo de apoio a triagem. A solucao nao possui finalidade clinica real; seu objetivo e demonstrar integracao entre ciencia de dados, persistencia de modelo, inferencia local e organizacao de agentes especializados.

## 👥 Integrantes

- Jhonatan Salles - RM 554190
- Eduardo Carvalho - RM 559438

## 🎯 Objetivo

Desenvolver um sistema capaz de prever pico de risco cardiaco a partir de variaveis clinicas simuladas e integrar essa predicao a uma arquitetura multiagente. O fluxo completo contempla:

- geracao de uma base sintetica de pacientes;
- treinamento e avaliacao de um modelo preditivo;
- salvamento do modelo treinado em arquivo `.joblib`;
- inferencia para novos pacientes simulados;
- classificacao do risco em baixo, moderado ou alto;
- consulta a protocolos simulados conforme a classificacao;
- demonstracao local sem necessidade de API externa;
- implementacao opcional com OpenAI Agents SDK.

## 🧠 Visao Geral da Solucao

O pipeline do projeto funciona em quatro etapas principais:

1. Criacao dos dados simulados com variaveis associadas ao contexto cardiaco.
2. Treinamento de um modelo Random Forest para prever a probabilidade de pico de risco.
3. Classificacao do paciente conforme a probabilidade prevista pelo modelo.
4. Consulta a protocolos simulados e montagem da resposta final pelo fluxo multiagente.

As variaveis usadas pelo modelo sao:

- idade;
- frequencia cardiaca;
- SPO2;
- pressao sistolica;
- carga do sistema;
- disponibilidade de recursos.

## 🤖 Arquitetura Multiagente

A solucao separa responsabilidades em agentes especializados:

- **Agente Analista de Risco** 🩺: consulta o modelo preditivo, calcula a probabilidade prevista e define a classificacao do risco.
- **Agente Especialista em Protocolos** 📋: consulta a base simulada de protocolos conforme o risco classificado.
- **Agente Orquestrador** 🔄: coordena o fluxo entre os agentes, consolida os resultados e gera a resposta final.

Essa separacao facilita a manutencao do projeto, permite evoluir cada parte de forma independente e demonstra o uso de agentes como componentes de uma arquitetura organizada.

## 📁 Estrutura do Projeto

```text
cardioia-fase6/
  data/
    base_sintetica_cardioia.csv
    protocolos.json
  docs/
    relatorio_pdf_base.md
    relatorio_tecnico_modelo.md
    resumo_entrega.md
  models/
    modelo_pico_risco.joblib
  notebooks/
    01_modelo_preditivo_cardioia.ipynb
  scripts/
    treinar_modelo.py
  src/
    agentes_cardioia.py
    demo_sem_api.py
    modelo_risco.py
    protocolos.py
  requirements.txt
```

## 🧩 Principais Arquivos

- `notebooks/01_modelo_preditivo_cardioia.ipynb`: notebook principal com geracao da base, treino, avaliacao e salvamento do modelo.
- `scripts/treinar_modelo.py`: alternativa para treinar o modelo via terminal.
- `src/modelo_risco.py`: carrega o modelo salvo, executa a previsao e classifica o risco.
- `src/protocolos.py`: consulta os protocolos simulados por categoria de risco.
- `src/demo_sem_api.py`: executa o fluxo local completo sem depender de chave de API.
- `src/agentes_cardioia.py`: implementa a versao com agentes e orquestracao.
- `data/protocolos.json`: base simulada de protocolos de resposta.
- `docs/resumo_entrega.md`: resumo da entrega e roteiro de demonstracao.
- `docs/relatorio_tecnico_modelo.md`: explicacao tecnica do modelo preditivo.

## 📊 Modelo Preditivo

O algoritmo utilizado foi Random Forest, escolhido por ser adequado para bases tabulares, robusto em cenarios com relacoes nao lineares e simples de explicar em um contexto academico.

Na execucao validada do notebook, o modelo obteve:

- acuracia: `0.8320`;
- f1-score da classe 0: `0.83`;
- f1-score da classe 1: `0.83`.

Esses resultados sao suficientes para a proposta do projeto, pois demonstram que o modelo aprendeu a regra simulada de risco e consegue produzir uma probabilidade utilizavel pelo restante do pipeline.

## 🚀 Como Executar

1. Crie e ative um ambiente Python.

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Execute o notebook para gerar a base sintetica e o modelo treinado.

```text
notebooks/01_modelo_preditivo_cardioia.ipynb
```

Opcao equivalente pelo terminal:

```bash
python scripts/treinar_modelo.py
```

3. Execute o fluxo local sem API externa.

```bash
python src/demo_sem_api.py
```

4. Para executar a versao com OpenAI Agents SDK, configure a variavel de ambiente e rode o arquivo de agentes.

```bash
set OPENAI_API_KEY=sua_chave_aqui
python src/agentes_cardioia.py
```

## ✅ Exemplo de Saida Validada

```json
{
  "entrada_paciente": {
    "idade": 68,
    "frequencia_cardiaca": 118,
    "spo2": 91,
    "pressao_sistolica": 155,
    "carga_sistema": 0.82,
    "disponibilidade_recursos": 0.35
  },
  "probabilidade_prevista": 0.992,
  "classificacao_risco": "alto",
  "protocolos_sugeridos": [
    "Acionar protocolo de prioridade para avaliacao imediata.",
    "Encaminhar para suporte assistencial conforme recursos disponiveis.",
    "Registrar alerta critico e recomendar acompanhamento continuo."
  ],
  "justificativa": "Fluxo local equivalente ao pipeline: paciente -> risco -> protocolos -> resposta final."
}
```

## 📚 Documentacao de Apoio

Os documentos complementares estao na pasta `docs/`:

- `resumo_entrega.md`: apresenta a entrega, os componentes principais e o roteiro de demonstracao.
- `relatorio_tecnico_modelo.md`: descreve o algoritmo, as metricas, a interpretacao e as limitacoes do modelo.
- `relatorio_pdf_base.md`: base textual para relatorio academico.

## 🎙️ Observacao Sobre Demonstracao

A entrega prioriza o codigo executavel, o notebook validado e a documentacao tecnica do projeto. Em caso de limitacoes tecnicas durante a gravacao, como indisponibilidade de microfone ou camera, a demonstracao pode ser realizada diretamente pelo notebook e pelo comando `python src/demo_sem_api.py`, que reproduzem o fluxo principal da solucao.

## ⚠️ Limitacoes

Este projeto usa dados sinteticos e protocolos simulados apenas para fins academicos. O sistema nao deve ser utilizado como ferramenta medica real, nao substitui avaliacao profissional e nao possui validacao clinica.

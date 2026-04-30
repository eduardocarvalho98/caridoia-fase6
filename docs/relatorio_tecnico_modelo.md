# Relatorio Tecnico - Modelo Preditivo

## Escolha do algoritmo

Foi utilizado um modelo supervisionado de classificacao baseado em Random Forest. A escolha se justifica por ser um algoritmo simples de aplicar, robusto para bases tabulares e adequado para capturar relacoes nao lineares entre variaveis clinicas simuladas, como idade, frequencia cardiaca, SPO2, pressao sistolica, carga do sistema e disponibilidade de recursos.

## Preparacao dos dados

A base sintetica foi gerada com variaveis numericas simuladas. A variavel alvo `pico_risco` foi definida a partir de uma regra probabilistica simplificada, considerando fatores que aumentam o risco, como idade elevada, frequencia cardiaca alta, SPO2 baixa, pressao sistolica elevada, alta carga do sistema e baixa disponibilidade de recursos.

## Metricas

O desempenho foi avaliado com acuracia, relatorio de classificacao e matriz de confusao. A acuracia indica a proporcao geral de acertos do modelo. A matriz de confusao permite observar erros por classe, diferenciando casos corretamente classificados de falsos positivos e falsos negativos.

Na execucao validada do notebook, o modelo obteve acuracia de `0.8320`. Para a classe sem pico de risco, o f1-score foi `0.83`; para a classe com pico de risco, o f1-score tambem foi `0.83`. Esses resultados sao adequados para a proposta academica, pois demonstram que o modelo aprendeu a regra simulada de geracao do risco.

## Interpretacao

Como a base e sintetica, os resultados tendem a refletir bem a regra usada na geracao dos dados. O objetivo principal nao e obter um modelo clinico real, mas demonstrar o ciclo completo de Machine Learning: geracao da base, separacao treino/teste, treinamento, avaliacao, salvamento do modelo e simulacao de previsao para novo paciente.

## Limitacoes e melhorias

As principais limitacoes sao o uso de dados simulados, ausencia de validacao clinica e simplificacao dos protocolos. Como melhoria, seria possivel usar uma base real anonimizada, validar o modelo com profissionais de saude, testar outros algoritmos e calibrar melhor as probabilidades previstas.

# Previsão horária de demanda elétrica

Modelo supervisionado de regressão linear que usa turno diurno (08h às 18h, término exclusivo), dia útil (segunda a sexta) e a interação entre eles. O ajuste usa a média observada em cada combinação. A referência de comparação repete a demanda medida 24 horas antes.

Na pasta do projeto:

```sh
python prever.py
python prever.py --csv medicoes.csv
```

Sem argumentos, o programa gera 70 dias de leituras sintéticas com semente fixa. Para usar dados próprios, forneça pelo menos 14 dias consecutivos com uma linha por hora, em ordem cronológica, conforme o formato abaixo.

```csv
instante,demanda_kw
2026-01-01T00:00:00,55.2
2026-01-01T01:00:00,56.1
```

Os primeiros 80% dos registros servem para treino e os últimos 20% para avaliação. Em 336 horas de teste sintético, o erro absoluto médio foi de 2,47 kW para o modelo e 8,94 kW para a referência. O simulador incorpora efeitos de turno e dia útil, o que favorece esse modelo. A última linha mostra a previsão da próxima hora após reajustar o modelo com todo o histórico.

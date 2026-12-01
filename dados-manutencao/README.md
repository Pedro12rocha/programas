# Indicadores de manutenção por ativo

O script importa um CSV para SQLite e executa a consulta em `indicadores.sql`. Cada linha representa um turno de um ativo. Use um identificador de turno único por ativo, incluindo a data quando houver vários dias.

Na pasta do projeto, execute:

```sh
python relatorio.py
python relatorio.py turnos.csv > resultado.csv
```

A disponibilidade é a fração do tempo previsto em que o ativo operou. A consulta soma os minutos antes de calcular a porcentagem, para ponderar turnos de durações diferentes. A produtividade divide o total produzido pelas horas efetivas de operação. Quando todo o tempo foi de parada, esse indicador fica em branco.

No exemplo, a Esteira C lidera as perdas, com 120 minutos de parada em 960 previstos e disponibilidade de 87,5%. A Bomba B ficou disponível por 95,83% do tempo.

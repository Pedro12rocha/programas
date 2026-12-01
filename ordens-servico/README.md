# Ordens de serviço em SQLite

Aplicação de terminal para registrar uma demanda de manutenção, consultar sua situação e encerrar o atendimento. O histórico fica em `ordens.sqlite3` na pasta em que o comando é executado. Datas e horas são registradas em UTC.

Em uma pasta com o script e um banco novo:

```sh
python ordens.py abrir "Esteira C" "Inspecionar correia"
python ordens.py listar
python ordens.py concluir 1
python ordens.py listar
```

Em um banco existente, use o ID exibido na abertura. A tentativa de concluir uma ordem encerrada ou inexistente retorna código 1. Para escolher o arquivo do banco, use `python ordens.py --banco manutencao.sqlite3 listar`.

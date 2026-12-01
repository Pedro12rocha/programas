"""Prevê a demanda horária e compara o modelo com a persistência diária."""
import argparse
import csv
import math
import random
import statistics
from datetime import datetime, timedelta
from pathlib import Path


def dados_sinteticos():
    rng = random.Random(42)
    inicio = datetime(2026, 1, 1)
    for hora in range(24 * 70):
        instante = inicio + timedelta(hours=hora)
        turno = 8 <= instante.hour < 18
        util = instante.weekday() < 5
        demanda = 55 + 26 * turno + 14 * util + 20 * turno * util + rng.gauss(0, 3)
        yield instante, demanda


def atributos(t):
    turno = int(8 <= t.hour < 18)
    util = int(t.weekday() < 5)
    return (1, turno, util, turno * util)


def prever(pesos, instante):
    return sum(w * x for w, x in zip(pesos, atributos(instante)))


def treinar(dados):
    # As quatro combinações de turno e dia permitem ajustar este modelo
    # linear com interação diretamente pelas médias dos grupos.
    grupos = {(turno, util): [] for turno in (0, 1) for util in (0, 1)}
    for instante, demanda in dados:
        _, turno, util, _ = atributos(instante)
        grupos[turno, util].append(demanda)
    if not all(grupos.values()):
        raise ValueError("O treino precisa cobrir turnos em dias úteis e finais de semana.")
    base, fim_turno, util_fora, util_turno = (
        statistics.mean(grupos[chave]) for chave in [(0, 0), (1, 0), (0, 1), (1, 1)])
    return base, fim_turno - base, util_fora - base, util_turno - fim_turno - util_fora + base


def ler_csv(arquivo):
    with arquivo.open(encoding="utf-8-sig", newline="") as entrada:
        for linha in csv.DictReader(entrada):
            yield datetime.fromisoformat(linha["instante"]), float(linha["demanda_kw"])


def executar(dados):
    if len(dados) < 24 * 14:
        raise ValueError("Forneça pelo menos 14 dias de medições horárias.")
    for i, (instante, valor) in enumerate(dados):
        if not math.isfinite(valor) or valor < 0:
            raise ValueError("A demanda deve ser finita e não negativa.")
        if i and instante - dados[i - 1][0] != timedelta(hours=1):
            raise ValueError("As medições precisam ser horárias, consecutivas e ordenadas.")
    corte = len(dados) * 4 // 5
    pesos = treinar(dados[:corte])
    teste = dados[corte:]
    erros = [abs(prever(pesos, t) - y) for t, y in teste]
    referencia = [abs(y - dados[i - 24][1]) for i, (_, y) in enumerate(teste, corte)]
    print(f"Treino: {corte} horas | Teste: {len(teste)} horas")
    print(f"MAE modelo: {statistics.mean(erros):.2f} kW")
    print(f"MAE mesmo horário de ontem: {statistics.mean(referencia):.2f} kW")
    proxima = dados[-1][0] + timedelta(hours=1)
    print(f"Previsão para {proxima.isoformat()}: {prever(treinar(dados), proxima):.2f} kW")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    try:
        executar(list(ler_csv(args.csv) if args.csv else dados_sinteticos()))
    except (OSError, KeyError, ValueError, TypeError) as erro:
        parser.exit(2, f"{erro}\n")

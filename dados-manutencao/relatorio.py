"""Consolida produção e paradas por ativo a partir de um CSV de turnos."""
import argparse
import csv
import sqlite3
import sys
from pathlib import Path

PASTA = Path(__file__).resolve().parent


def relatorio(arquivo):
    with sqlite3.connect(":memory:") as db, arquivo.open(encoding="utf-8-sig", newline="") as entrada:
        db.execute("""CREATE TABLE turnos (
            ativo TEXT NOT NULL CHECK(length(trim(ativo)) > 0), turno TEXT NOT NULL,
            previsto INTEGER CHECK(previsto > 0), parada INTEGER CHECK(parada BETWEEN 0 AND previsto),
            unidades INTEGER CHECK(unidades >= 0), PRIMARY KEY(ativo, turno))""")
        for linha, item in enumerate(csv.DictReader(entrada), 2):
            try:
                valores = [int(item[k]) for k in ("minutos_previstos", "minutos_parados", "unidades")]
                db.execute("INSERT INTO turnos VALUES (?, ?, ?, ?, ?)", (item["ativo"], item["turno"], *valores))
            except (KeyError, TypeError, ValueError, sqlite3.IntegrityError) as erro:
                raise ValueError(f"Linha {linha} inválida: {erro}") from erro
        consulta = db.execute((PASTA / "indicadores.sql").read_text(encoding="utf-8"))
        saida = csv.writer(sys.stdout)
        saida.writerow([coluna[0] for coluna in consulta.description])
        saida.writerows(consulta)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", type=Path, default=PASTA / "turnos.csv")
    args = parser.parse_args()
    try:
        relatorio(args.csv)
    except (OSError, ValueError) as erro:
        parser.exit(2, f"{erro}\n")

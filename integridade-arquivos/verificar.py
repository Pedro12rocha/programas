"""Compara arquivos locais com um inventário SHA-256."""
import argparse
import hashlib
import json
from pathlib import Path
import os


def inventario(pasta):
    resultado = {}
    def falha(erro):
        raise erro
    for raiz, _, nomes in os.walk(pasta, onerror=falha):
        for nome in nomes:
            arquivo = Path(raiz, nome)
            if arquivo.is_symlink() or not arquivo.is_file():
                continue
            resumo = hashlib.sha256()
            with arquivo.open("rb") as entrada:
                for bloco in iter(lambda: entrada.read(65536), b""):
                    resumo.update(bloco)
            resultado[arquivo.relative_to(pasta).as_posix()] = resumo.hexdigest()
    return resultado


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("acao", choices=["registrar", "comparar"])
    parser.add_argument("pasta", type=Path)
    parser.add_argument("referencia", type=Path)
    args = parser.parse_args()
    pasta = args.pasta.resolve()
    referencia = args.referencia.resolve()
    if not pasta.is_dir() or referencia.is_relative_to(pasta):
        parser.error("Informe uma pasta existente e uma referência fora dela.")
    try:
        atual = inventario(pasta)
        if args.acao == "registrar":
            with referencia.open("x", encoding="utf-8") as saida:
                json.dump(atual, saida, indent=2, sort_keys=True, ensure_ascii=False)
            print(f"{len(atual)} arquivo(s) registrado(s).")
            return 0
        anterior = json.loads(referencia.read_text(encoding="utf-8"))
        if not isinstance(anterior, dict) or not all(isinstance(v, str) and len(v) == 64 for v in anterior.values()):
            parser.error("Referência inválida.")
        alteracoes = 0
        for nome in sorted(anterior.keys() | atual.keys()):
            if anterior.get(nome) == atual.get(nome):
                continue
            estado = "adicionado" if nome not in anterior else "removido" if nome not in atual else "modificado"
            print(f"{estado}: {nome}")
            alteracoes += 1
        print(f"{alteracoes} diferença(s).")
        return int(bool(alteracoes))
    except (OSError, ValueError) as erro:
        parser.exit(2, f"{erro}\n")


if __name__ == "__main__":
    raise SystemExit(main())

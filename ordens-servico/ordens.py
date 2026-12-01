"""Registra ordens de manutenção em um banco SQLite local."""
import argparse
import sqlite3


def texto(valor):
    if not valor.strip():
        raise argparse.ArgumentTypeError("Informe um texto.")
    return valor.strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--banco", default="ordens.sqlite3")
    comandos = parser.add_subparsers(dest="acao", required=True)
    nova = comandos.add_parser("abrir")
    nova.add_argument("ativo", type=texto)
    nova.add_argument("descricao", type=texto)
    comandos.add_parser("listar")
    comandos.add_parser("concluir").add_argument("id", type=int)
    args = parser.parse_args()
    with sqlite3.connect(args.banco) as db:
        db.execute("""CREATE TABLE IF NOT EXISTS ordens (
            id INTEGER PRIMARY KEY, ativo TEXT NOT NULL, descricao TEXT NOT NULL,
            abertura TEXT DEFAULT CURRENT_TIMESTAMP, conclusao TEXT)""")
        if args.acao == "abrir":
            resultado = db.execute("INSERT INTO ordens (ativo, descricao) VALUES (?, ?)",
                                   (args.ativo, args.descricao))
            print(f"Ordem {resultado.lastrowid} aberta.")
        elif args.acao == "concluir":
            resultado = db.execute("""UPDATE ordens SET conclusao = CURRENT_TIMESTAMP
                                      WHERE id = ? AND conclusao IS NULL""", (args.id,))
            if not resultado.rowcount:
                parser.exit(1, "Ordem inexistente ou já concluída.\n")
            print(f"Ordem {args.id} concluída.")
        else:
            print("ID | Ativo | Descrição | Abertura UTC | Conclusão UTC")
            for ordem in db.execute("SELECT id, ativo, descricao, abertura, conclusao FROM ordens ORDER BY id"):
                print(" | ".join(str(campo) if campo is not None else "Em aberto" for campo in ordem))


if __name__ == "__main__":
    main()

import sqlite3


def criar_banco(conexao):
    conexao.execute(
        "CREATE TABLE IF NOT EXISTS clientes (id INTEGER PRIMARY KEY, nome TEXT NOT NULL)"
    )
    conexao.execute("DELETE FROM clientes")
    conexao.executemany(
        "INSERT INTO clientes (nome) VALUES (?)",
        [("alice",), ("bruno",), ("carla",)],
    )


def consulta_insegura(conexao, nome):
    sql = "SELECT id, nome FROM clientes WHERE nome = '" + nome + "'"
    return conexao.execute(sql).fetchall()


def consulta_segura(conexao, nome):
    sql = "SELECT id, nome FROM clientes WHERE nome = ?"
    return conexao.execute(sql, (nome,)).fetchall()


if __name__ == "__main__":
    with sqlite3.connect(":memory:") as conexao:
        criar_banco(conexao)
        entrada_normal = "alice"
        entrada_maliciosa = "' OR 1=1 --"

        print("Consulta insegura com entrada normal:")
        print(consulta_insegura(conexao, entrada_normal))

        print("\nConsulta insegura com tentativa de SQLi:")
        print(consulta_insegura(conexao, entrada_maliciosa))

        print("\nConsulta segura com entrada normal:")
        print(consulta_segura(conexao, entrada_normal))

        print("\nConsulta segura com tentativa de SQLi:")
        print(consulta_segura(conexao, entrada_maliciosa))

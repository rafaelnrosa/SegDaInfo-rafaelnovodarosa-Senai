import sqlite3
import unittest

from sanitizacao_sql import consulta_insegura, consulta_segura, criar_banco


class SanitizacaoSqlTest(unittest.TestCase):
    def setUp(self):
        self.conexao = sqlite3.connect(":memory:")
        criar_banco(self.conexao)

    def tearDown(self):
        self.conexao.close()

    def test_consulta_segura_retorna_cliente_informado(self):
        resultado = consulta_segura(self.conexao, "alice")
        self.assertEqual(resultado, [(1, "alice")])

    def test_consulta_segura_bloqueia_tentativa_sqli(self):
        resultado = consulta_segura(self.conexao, "' OR 1=1 --")
        self.assertEqual(resultado, [])

    def test_consulta_insegura_ilustra_risco_sqli(self):
        resultado = consulta_insegura(self.conexao, "' OR 1=1 --")
        self.assertEqual(len(resultado), 3)


if __name__ == "__main__":
    unittest.main()

"""Testes das métricas de sessão (V7 do plano do cofre)."""

import json
import os
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import medir_sessao as m  # noqa: E402

SESSAO = "cc5d1df4-9a8d-4de0-855e-291a3e487ef5"


def uso(entrada=10, saida=100, criado=1000, lido=5000):
    return {"input_tokens": entrada, "output_tokens": saida, "cache_creation_input_tokens": criado, "cache_read_input_tokens": lido}


def linha(**kw):
    return {"sessionId": SESSAO, **kw}


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def registro(self, *linhas, nome=f"{SESSAO}.jsonl"):
        arq = self.raiz / nome
        arq.write_text("\n".join(json.dumps(l, ensure_ascii=False) for l in linhas) + "\n", encoding="utf-8")
        return arq


class TestMedir(Base):
    def test_soma_tokens_acha_o_maior_contexto_e_conta_compactacoes(self):
        arq = self.registro(
            linha(timestamp="2026-09-24T10:00:00.000Z", message={"role": "user", "content": "segredo do usuário"}),
            linha(timestamp="2026-09-24T11:00:00.000Z", message={"role": "assistant", "usage": uso(10, 100, 1000, 5000)}),
            linha(timestamp="2026-09-24T12:30:00.000Z", isCompactSummary=True, message={"role": "user", "content": "resumo"}),
            linha(timestamp="2026-09-24T13:00:00.000Z", message={"role": "assistant", "usage": uso(20, 50, 200, 9000)}),
            linha(type="system", subtype="compact_boundary"),
            linha(message={"role": "assistant", "content": "sem uso registrado"}),
            linha(message={"role": "user", "usage": uso()}),                   # uso só conta em resposta do assistente
        )
        r = m.medir(arq, SESSAO)
        self.assertEqual(r["respostas"], 2)
        self.assertEqual(r["tokens_gerados"], 150)
        self.assertEqual(r["cache_lido"], 14000)
        self.assertEqual(r["cache_criado"], 1200)
        self.assertEqual(r["entrada_direta"], 30)
        self.assertEqual(r["maior_contexto"], 20 + 9000 + 200)
        self.assertEqual(r["compactacoes"], 2)
        self.assertEqual(r["duracao_h"], 3.0)
        self.assertNotIn("segredo", json.dumps(r))                                # nunca devolve texto de mensagem

    def test_registro_sem_uso_devolve_zeros_e_duracao_indefinida(self):
        arq = self.registro(linha(message={"role": "user", "content": "oi"}))
        r = m.medir(arq, SESSAO)
        self.assertEqual((r["respostas"], r["maior_contexto"], r["duracao_h"]), (0, 0, None))

    def test_linhas_ilegiveis_sao_ignoradas(self):
        arq = self.registro(linha(message={"role": "assistant", "usage": uso()}))
        arq.write_text(arq.read_text(encoding="utf-8") + "{isto nao e json\n\n", encoding="utf-8")
        self.assertEqual(m.medir(arq, SESSAO)["respostas"], 1)

    def test_recusa_sessao_diferente_ou_sem_id(self):
        outra = self.registro({"sessionId": "00000000-0000-0000-0000-000000000000", "message": {"role": "assistant", "usage": uso()}})
        with self.assertRaises(m.ErroMedicao):
            m.medir(outra, SESSAO)
        sem_id = self.registro({"message": {"role": "assistant", "usage": uso()}}, nome="sem.jsonl")
        with self.assertRaises(m.ErroMedicao):
            m.medir(sem_id, SESSAO)

    def test_uso_com_campos_nulos(self):
        arq = self.registro(linha(message={"role": "assistant", "usage": {"input_tokens": None, "output_tokens": 5}}))
        self.assertEqual(m.medir(arq, SESSAO)["tokens_gerados"], 5)

    def test_id_de_sessao_nao_aceita_caminho(self):
        for ruim in ("../x", "", "abc", "cc5d1df4/../x", "cc5d1df4-9a8d;rm -rf"):
            with self.subTest(ruim=ruim):
                with self.assertRaises(m.ErroMedicao):
                    m.caminho_da_sessao(ruim, self.raiz)
        with self.assertRaises(m.ErroMedicao):
            m.caminho_da_sessao(SESSAO, self.raiz)
        self.registro(linha())
        self.assertTrue(m.caminho_da_sessao(SESSAO, self.raiz).is_file())


class TestCargaFixa(Base):
    def test_soma_so_o_que_existe(self):
        a, b = self.raiz / "a" / "CLAUDE.md", self.raiz / "b" / "MEMORY.md"
        for arq, n in ((a, 100), (b, 50)):
            arq.parent.mkdir()
            arq.write_bytes(b"x" * n)
        total, detalhe = m.carga_fixa([a, b, self.raiz / "nao_existe.md"])
        self.assertEqual(total, 150)
        self.assertEqual(len(detalhe), 2)

    def test_arquivos_padrao_sao_os_tres_de_arranque(self):
        arqs = m.arquivos_de_carga_fixa(self.raiz, self.raiz)
        self.assertEqual([a.name for a in arqs], ["CLAUDE.md", "CLAUDE.md", "MEMORY.md"])

    def test_dois_claude_md_com_o_mesmo_nome_nao_se_sobrescrevem(self):
        a, b = self.raiz / "usuario" / "CLAUDE.md", self.raiz / "projeto" / "CLAUDE.md"
        for arq, n in ((a, 10), (b, 20)):
            arq.parent.mkdir()
            arq.write_bytes(b"x" * n)
        total, detalhe = m.carga_fixa([a, b])
        self.assertEqual((total, len(detalhe)), (30, 2))


class TestRegistrar(Base):
    MEDICAO = {"respostas": 3, "tokens_gerados": 1234567, "cache_lido": 9, "cache_criado": 1, "entrada_direta": 2,
               "maior_contexto": 965511, "compactacoes": 4, "duracao_h": 23.1, "tamanho_mb": 62.9}

    def test_cria_nota_com_metadados_e_acrescenta_linhas(self):
        agora = datetime(2026, 9, 25, 12, 0)
        m.registrar_medicao(self.raiz, self.MEDICAO, 37007, SESSAO, "linha de base | teste", agora)
        m.registrar_medicao(self.raiz, {**self.MEDICAO, "maior_contexto": 100}, 20000, SESSAO, "depois", agora)
        texto = (self.raiz / m.NOME_NOTA).read_text(encoding="utf-8")
        self.assertTrue(texto.startswith("---\ntipo: registro"))
        self.assertIn("resumo:", texto)
        self.assertEqual(texto.count("| 2026-09-25 12:00 | cc5d1df4 |"), 2)
        self.assertIn("1.234.567", texto)
        self.assertIn("965.511", texto)
        self.assertIn("linha de base / teste", texto)                             # barra vertical é escapada
        self.assertEqual(texto.count("| Data | Sessão |"), 1)                          # cabeçalho criado uma vez só

    def test_cofre_inexistente(self):
        with self.assertRaises(m.ErroMedicao):
            m.registrar_medicao(self.raiz / "nao", self.MEDICAO, 1, SESSAO)

    def test_linha_de_comando_ponta_a_ponta(self):
        self.registro(linha(timestamp="2026-09-24T10:00:00.000Z", message={"role": "assistant", "usage": uso()}))
        cofre = self.raiz / "cofre"
        cofre.mkdir()
        cod = m.principal(["--sessao", SESSAO, "--registros", str(self.raiz), "--cofre", str(cofre), "--registrar", "--observacao", "teste"])
        self.assertEqual(cod, 0)
        self.assertTrue((cofre / m.NOME_NOTA).exists())
        self.assertEqual(m.principal(["--sessao", "../x", "--registros", str(self.raiz)]), 2)
        self.assertEqual(m.principal(["--sessao", SESSAO, "--registros", str(self.raiz / "nada")]), 2)


if __name__ == "__main__":
    unittest.main()

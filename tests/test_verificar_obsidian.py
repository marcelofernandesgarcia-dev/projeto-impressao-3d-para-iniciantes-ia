"""Testes do diagnóstico do conector do Obsidian (parte pura; a coleta depende do Obsidian aberto)."""

import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import verificar_obsidian as v  # noqa: E402

OK = {"obsidian_rodando": True, "porta_aberta": True, "api_responde": True, "chave_ambiente_definida": True,
      "chave_ambiente_status": 200, "mcp_status_com_chave_ambiente": 200, "config_encontrada": True,
      "config_url": "http://127.0.0.1:27123/mcp", "config_bearer": True, "chaves_iguais": True, "chave_config_status": 200}


def com(**mudancas):
    return {**OK, **mudancas}


def mensagens(o):
    return " | ".join(m + " " + p for _, m, p in v.diagnosticar(o))


class TestDiagnostico(unittest.TestCase):
    def test_tudo_certo(self):
        r = v.diagnosticar(OK)
        self.assertEqual([n for n, _, _ in r], ["ok"])
        self.assertIn("conversa nova", r[0][2])

    def test_obsidian_fechado_tem_prioridade(self):
        r = v.diagnosticar(com(obsidian_rodando=False, porta_aberta=False))
        self.assertEqual(len(r), 1)
        self.assertIn("Abra o Obsidian", r[0][2])

    def test_porta_fechada_ou_api_muda_apontam_para_o_plugin(self):
        for mud in (dict(porta_aberta=False), dict(api_responde=False)):
            with self.subTest(mud=mud):
                r = v.diagnosticar(com(**mud))
                self.assertEqual(len(r), 1)
                self.assertIn("Local REST API", r[0][2])
                self.assertIn("27123", r[0][2])

    def test_o_caso_de_25_09_2026_chave_da_configuracao_recusada(self):
        r = mensagens(com(chaves_iguais=False, chave_config_status=401))
        self.assertIn("diferente da chave da variável de ambiente", r)
        self.assertIn("HTTP 401", r)
        self.assertIn("passo 4", r)

    def test_chave_da_configuracao_recusada_mesmo_igual_a_do_ambiente(self):
        r = mensagens(com(chaves_iguais=True, chave_ambiente_status=401, chave_config_status=401))
        self.assertIn("recusada pelo servidor", r)

    def test_variavel_de_ambiente_ausente_e_recusada(self):
        self.assertIn("não está definida", mensagens(com(chave_ambiente_definida=False, chave_ambiente_status=None)))
        self.assertIn("A chave mudou no plugin", mensagens(com(chave_ambiente_status=403, chaves_iguais=True, chave_config_status=200)))

    def test_configuracao_ausente_url_errada_e_sem_bearer(self):
        self.assertIn("não está na configuração", mensagens(com(config_encontrada=False)))
        self.assertIn("URL da configuração", mensagens(com(config_url="http://localhost:1/mcp")))
        self.assertIn("Bearer", mensagens(com(config_bearer=False)))

    def test_varios_problemas_aparecem_juntos(self):
        r = v.diagnosticar(com(chave_ambiente_status=401, chave_config_status=401, config_bearer=False))
        self.assertGreaterEqual(len(r), 3)
        self.assertTrue(all(n == "erro" for n, _, _ in r))

    def test_sem_confirmacao_de_autenticacao_nao_declara_sucesso(self):
        r = v.diagnosticar(com(chave_config_status=None, mcp_status_com_chave_ambiente=None))
        self.assertEqual(r[0][0], "erro")
        self.assertIn("confirmar", r[0][1])

    def test_observacoes_vazias_nao_quebram(self):
        self.assertEqual(v.diagnosticar({})[0][0], "erro")


class TestChaves(unittest.TestCase):
    def test_comparacao(self):
        self.assertTrue(v.chaves_iguais("Bearer abc", "Bearer abc"))
        self.assertFalse(v.chaves_iguais("Bearer abc", "Bearer abd"))
        self.assertFalse(v.chaves_iguais("", ""))                 # duas ausentes não são iguais
        self.assertFalse(v.chaves_iguais(None, "x"))
        self.assertFalse(v.chaves_iguais("x", None))
        self.assertTrue(v.chaves_iguais("chave com acento é", "chave com acento é"))


class TestColeta(unittest.TestCase):
    def test_coleta_com_config_e_servidor_simulados_sem_vazar_segredo(self):
        segredo = "SEGREDO-DE-TESTE-123"
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp) / "claude.json"
            cfg.write_text(json.dumps({"mcpServers": {"obsidian": {"type": "http", "url": "http://127.0.0.1:27123/mcp",
                                                                   "headers": {"Authorization": "Bearer antigo"}}}}), encoding="utf-8")
            respostas = {"Bearer " + segredo: 200, "Bearer antigo": 401}
            with mock.patch.object(v, "_obsidian_rodando", return_value=True), mock.patch.object(v, "_porta_aberta", return_value=True), \
                 mock.patch.object(v, "_http", return_value=200), mock.patch.object(v, "_chave_do_ambiente", return_value=segredo), \
                 mock.patch.object(v, "_status_mcp", side_effect=lambda a: respostas[a]):
                o = v.coletar(cfg)
                saida = io.StringIO()
                with redirect_stdout(saida), mock.patch.object(v, "coletar", return_value=o):
                    codigo = v.principal()
        self.assertEqual(codigo, 1)
        self.assertEqual((o["chave_ambiente_status"], o["chave_config_status"], o["chaves_iguais"]), (200, 401, False))
        self.assertNotIn(segredo, saida.getvalue())
        self.assertNotIn("antigo", saida.getvalue())
        self.assertNotIn(segredo, json.dumps(o))

    def test_config_ilegivel_ou_sem_servidor(self):
        with tempfile.TemporaryDirectory() as tmp:
            ruim = Path(tmp) / "x.json"
            ruim.write_text("{nao json", encoding="utf-8")
            vazio = Path(tmp) / "y.json"
            vazio.write_text("{}", encoding="utf-8")
            with mock.patch.object(v, "_obsidian_rodando", return_value=True), mock.patch.object(v, "_porta_aberta", return_value=False):
                for cfg in (ruim, vazio, Path(tmp) / "nao_existe.json"):
                    with self.subTest(cfg=cfg.name):
                        self.assertFalse(v.coletar(cfg)["config_encontrada"])


if __name__ == "__main__":
    unittest.main()

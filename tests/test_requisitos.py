"""Testes da F1: validação de requisitos verificáveis."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import regras  # noqa: E402
import requisitos  # noqa: E402

RETENCAO = {"tipo": "retencao", "peca": "berco", "componente": "maquete_celular", "limite_mm": 30,
            "passo_mm": 1, "modos_livres_permitidos": ["+Y"]}
BOM = {"id": "R1", "texto": "O celular deve ficar preso em todas as direções, exceto a de inserção.", "tipo": "espacial",
       "metodo": "analise", "criterio": "bloqueado em 5 de 6 direções", "natureza_criterio": "decisao_do_usuario",
       "fonte": "decisão de projeto de 24/09/2026", "verificacao": RETENCAO}


def com(**mudancas):
    r = {**BOM, **mudancas}
    return {k: v for k, v in r.items() if v is not None}


class TestRequisito(unittest.TestCase):
    def test_requisito_bom_passa(self):
        self.assertIs(requisitos.validar_requisito(BOM), BOM)

    def test_campos_obrigatorios(self):
        for campo in ("id", "texto", "tipo", "metodo", "criterio", "natureza_criterio", "fonte", "verificacao"):
            with self.subTest(campo=campo):
                with self.assertRaises(regras.ErroConfiguracao):
                    requisitos.validar_requisito(com(**{campo: None}))

    def test_id_com_formato_errado(self):
        for ruim in ("1", "R", "r1", "R1000", "RX", ""):
            with self.subTest(id=ruim):
                with self.assertRaises(regras.ErroConfiguracao):
                    requisitos.validar_requisito(com(id=ruim))

    def test_texto_sem_deve_e_barrado(self):
        with self.assertRaises(regras.ErroConfiguracao) as ctx:
            requisitos.validar_requisito(com(texto="O celular fica preso."))
        self.assertIn("deve", str(ctx.exception))

    def test_termo_vago_exige_criterio_numerico(self):
        with self.assertRaises(regras.ErroConfiguracao) as ctx:
            requisitos.validar_requisito(com(texto="A peça deve ser fácil de retirar.", criterio="fácil para o usuário",
                                             metodo="demonstracao", verificacao=None))
        self.assertIn("vago", str(ctx.exception))
        requisitos.validar_requisito(com(texto="A peça deve ser fácil de retirar.", criterio="retirar em até 10 s",
                                         metodo="demonstracao", verificacao=None))

    def test_criterio_vazio_ou_so_espacos(self):
        for vazio in ("", "   ", 5):
            with self.subTest(criterio=vazio):
                with self.assertRaises(regras.ErroConfiguracao):
                    requisitos.validar_requisito(com(criterio=vazio))

    def test_metodo_e_natureza_invalidos(self):
        with self.assertRaises(regras.ErroConfiguracao):
            requisitos.validar_requisito(com(metodo="opiniao"))
        with self.assertRaises(regras.ErroConfiguracao):
            requisitos.validar_requisito(com(natureza_criterio="achismo"))

    def test_verificacao_automatica_precisa_dos_campos_do_tipo(self):
        incompleta = {k: v for k, v in RETENCAO.items() if k != "limite_mm"}
        with self.assertRaises(regras.ErroConfiguracao) as ctx:
            requisitos.validar_requisito(com(verificacao=incompleta))
        self.assertIn("limite_mm", str(ctx.exception))
        with self.assertRaises(regras.ErroConfiguracao):
            requisitos.validar_requisito(com(verificacao={"tipo": "telepatia"}))

    def test_verificacao_automatica_so_para_analise(self):
        with self.assertRaises(regras.ErroConfiguracao):
            requisitos.validar_requisito(com(metodo="teste"))

    def test_verificado_a_mao_exige_evidencia(self):
        base = com(metodo="teste", verificacao=None, texto="A peça deve suportar 60 graus C sem deformar.",
                   criterio="exposição a 60 graus C por 1 hora sem deformação visível ou medível")
        requisitos.validar_requisito({**base, "estado_manual": "pendente"})
        with self.assertRaises(regras.ErroConfiguracao):
            requisitos.validar_requisito({**base, "estado_manual": "verificado"})
        requisitos.validar_requisito({**base, "estado_manual": "verificado", "evidencia": "estufa a 60 graus C, 1 h, sem deformação"})
        with self.assertRaises(regras.ErroConfiguracao):
            requisitos.validar_requisito({**base, "estado_manual": "quase"})


class TestArquivo(unittest.TestCase):
    def test_arquivo_valido(self):
        lista = requisitos.validar_requisitos({"requisitos": [BOM, {**BOM, "id": "R2"}]})
        self.assertEqual([r["id"] for r in lista], ["R1", "R2"])

    def test_estruturas_invalidas(self):
        for ruim in (None, [], {}, {"requisitos": []}, {"requisitos": "x"}, {"requisitos": [5]}):
            with self.subTest(ruim=ruim):
                with self.assertRaises(regras.ErroConfiguracao):
                    requisitos.validar_requisitos(ruim)

    def test_id_repetido(self):
        with self.assertRaises(regras.ErroConfiguracao) as ctx:
            requisitos.validar_requisitos({"requisitos": [BOM, BOM]})
        self.assertIn("repetido", str(ctx.exception))

    def test_pendentes_manuais(self):
        manual = com(id="R2", metodo="teste", verificacao=None, criterio="60 graus C por 1 h")
        feito = com(id="R3", metodo="teste", verificacao=None, criterio="60 graus C por 1 h",
                    estado_manual="verificado", evidencia="feito")
        self.assertEqual(requisitos.pendentes_manuais([BOM, manual, feito]), ["R2"])


class TestArquivosReais(unittest.TestCase):
    def test_todo_arquivo_de_requisitos_do_projeto_e_valido(self):
        import json
        from pathlib import Path
        pasta = Path(__file__).resolve().parent.parent / "params"
        arquivos = sorted(pasta.glob("*.requisitos.json"))
        self.assertTrue(arquivos, "nenhum arquivo de requisitos encontrado")
        for arquivo in arquivos:
            with self.subTest(arquivo=arquivo.name):
                dados = json.loads(arquivo.read_text(encoding="utf-8"))
                self.assertEqual(dados["modelo"], arquivo.name.split(".")[0])
                requisitos.validar_requisitos(dados)

    def test_suporte_de_moto_tem_requisito_de_retencao(self):
        import json
        from pathlib import Path
        arquivo = Path(__file__).resolve().parent.parent / "params" / "suporte_celular_moto.requisitos.json"
        lista = requisitos.validar_requisitos(json.loads(arquivo.read_text(encoding="utf-8")))
        tipos = {r.get("verificacao", {}).get("tipo") for r in lista}
        self.assertIn("retencao", tipos)


if __name__ == "__main__":
    unittest.main()

"""Testes do decifra.py. Rodar: python3 -m unittest discover -s tests -v

Tudo com semente fixa: o mesmo resultado em qualquer máquina.
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import decifra as D  # noqa: E402

# Texto que NÃO está na demonstração nem foi usado para montar a tabela do português (~560 letras:
# cifra homofônica precisa de texto longo; com ~230 letras a leitura já falha).
TEXTO = (
    'O caminhao da cooperativa saiu cedo com as caixas de tomate e chegou na feira antes das sete. A dona'
    ' da banca conferiu o peso, anotou o valor no caderno e pediu mais duas caixas para sabado. Na volta,'
    ' o motorista parou no posto, calibrou os pneus e ligou para avisar que a estrada estava livre. No '
    'escritorio, a gerente abriu a planilha do mes e viu que tres clientes ainda nao tinham pago. Ela '
    'mandou uma mensagem educada para cada um, com o valor certo e a data combinada. Depois do almoco, '
    'chegou a resposta do primeiro: o pagamento sairia na segunda feira. O segundo pediu mais uma semana,'
    ' porque a colheita tinha atrasado com a chuva. O terceiro nao respondeu, e ela marcou uma ligacao '
    'para o fim da tarde.'
)


class TestNormaliza(unittest.TestCase):
    def test_tira_acento_e_pontuacao(self):
        self.assertEqual(D.normaliza("Ação, já! 1809"), "acaoja")


class TestCifrar(unittest.TestCase):
    def test_chave_reconstroi_o_texto(self):
        sinais, chave = D.cifrar(TEXTO, homofonos=3, semente=5)
        self.assertEqual("".join(chave[s] for s in sinais), D.normaliza(TEXTO))

    def test_homofonos_dao_mais_sinais(self):
        simples, _ = D.cifrar(TEXTO, homofonos=1, semente=5)
        varios, _ = D.cifrar(TEXTO, homofonos=4, semente=5)
        self.assertGreater(len(set(varios)), len(set(simples)))
        self.assertGreater(len(set(varios)), 26)  # mais sinais que letras: só homofônica resolve


class TestDecifrar(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = D.Pontuador()

    def test_cifra_simples(self):
        sinais, _ = D.cifrar(TEXTO, homofonos=1, semente=11)
        res = D.conferir(sinais, self.p, rodadas=3, passos=40000, semente=1)
        self.assertGreaterEqual(D.acerto(res["texto"], TEXTO), 0.95)
        self.assertEqual(res["situacao"], "estavel")

    def test_cifra_homofonica_com_mais_de_26_sinais(self):
        sinais, _ = D.cifrar(TEXTO, homofonos=4, semente=11)
        self.assertGreater(len(set(sinais)), 26)
        res = D.conferir(sinais, self.p, rodadas=4, passos=60000, semente=1)
        self.assertGreaterEqual(D.acerto(res["texto"], TEXTO), 0.9)
        self.assertEqual(res["situacao"], "estavel")

    def test_chave_parcial_fica_presa(self):
        sinais, chave = D.cifrar(TEXTO, homofonos=4, semente=11)
        conhecidos = dict(list(sorted(chave.items()))[:8])
        _, texto, _ = D.decifrar(sinais, self.p, fixos=conhecidos, passos=20000, semente=3)
        for p, s in enumerate(sinais):
            if s in conhecidos:
                self.assertEqual(texto[p], conhecidos[s])

    def test_texto_curto_demais_nao_engana(self):
        sinais, _ = D.cifrar("Leve o pao.", homofonos=1, semente=2)
        res = D.conferir(sinais, self.p, rodadas=4, passos=5000, semente=1)
        self.assertLess(D.acerto(res["texto"], "Leve o pao."), 0.9)

    def test_texto_curto_nunca_sai_estavel(self):
        # regressão: com 233 sinais, 2 rodadas de 4 concordavam num texto 45% certo e saía ESTÁVEL
        curto = TEXTO[:TEXTO.index("No ")]
        sinais, _ = D.cifrar(curto, homofonos=2, semente=11)
        self.assertLess(len(sinais), D.MINIMO_SINAIS)
        res = D.conferir(sinais, self.p, rodadas=4, passos=40000, semente=1)
        self.assertNotEqual(res["situacao"], "estavel")
        self.assertTrue(res["texto_curto"])

    def test_rodadas_diferentes_chegam_no_mesmo_texto(self):
        sinais, _ = D.cifrar(TEXTO, homofonos=2, semente=11)
        a = D.conferir(sinais, self.p, rodadas=2, passos=40000, semente=1)
        b = D.conferir(sinais, self.p, rodadas=2, passos=40000, semente=50)
        iguais = sum(1 for x, y in zip(a["texto"], b["texto"]) if x == y) / len(a["texto"])
        self.assertGreaterEqual(iguais, 0.95)


class TestLinhaDeComando(unittest.TestCase):
    def test_chave_invalida(self):
        with self.assertRaises(SystemExit):
            D._le_chave("12=ab")

    def test_chave_valida(self):
        self.assertEqual(D._le_chave("12=a, 47=É"), {"12": "a", "47": "e"})

    def test_demo_roda(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            D.main(["demo", "--homofonos", "2", "--passos", "30000"])
        self.assertIn("Leitura", buf.getvalue())
        self.assertIn("Acerto contra o texto original", buf.getvalue())


if __name__ == "__main__":
    unittest.main()

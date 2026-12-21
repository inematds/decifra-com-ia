#!/usr/bin/env python3
"""decifra.py — decifrador local de cifra de substituição em português.

Serve para cifra em que cada sinal (número ou símbolo) vale uma letra, inclusive quando a mesma letra
tem vários sinais diferentes (cifra homofônica). Usa recozimento simulado: tenta trocar a letra de um
sinal, vê se o texto ficou mais parecido com português de verdade e repete milhares de vezes, aceitando
às vezes uma troca pior no começo para não ficar preso. Roda no seu computador, só com a biblioteca
padrão do Python, sem internet e sem API.

Comandos:
  python3 decifra.py demo [--homofonos 2] [--semente 7]
  python3 decifra.py cifrar texto.txt [--homofonos 2] [--semente 7] [--chave-saida chave.txt]
  python3 decifra.py decifrar cifra.txt [--chave "12=a,47=e"] [--rodadas 4] [--passos 40000] [--simples] [--json]

O que ele NÃO faz: ler imagem ou letra de mão (os sinais entram como texto), adivinhar sinal que vale uma
palavra inteira, nem garantir que a leitura está certa. Quem confere é você: o relatório mostra se rodadas
independentes chegaram na mesma leitura.
"""
import argparse
import json
import math
import random
import sys
import unicodedata
from pathlib import Path

ALFABETO = "abcdefghijklmnopqrstuvwxyz"
TABELA = Path(__file__).resolve().parent / "dados" / "quadgramas-pt.json"
# Abaixo disso, rodadas que concordam não bastam: a leitura nunca sai ESTÁVEL.
MINIMO_SINAIS = 300

# Frequência aproximada das letras no português (%), usada só para sortear o palpite inicial
# e para dar mais sinais às letras comuns na demonstração.
FREQ_PT = {
    "a": 14.6, "e": 12.6, "o": 10.7, "s": 7.8, "r": 6.5, "i": 6.2, "n": 5.0, "d": 5.0, "m": 4.7,
    "u": 4.6, "t": 4.3, "c": 3.9, "l": 2.8, "p": 2.5, "v": 1.7, "g": 1.3, "h": 1.3, "q": 1.2,
    "b": 1.0, "f": 1.0, "z": 0.5, "j": 0.4, "x": 0.2, "k": 0.02, "w": 0.01, "y": 0.01,
}


def normaliza(texto):
    """Minúsculas, sem acento, só letras de a a z."""
    sem_acento = unicodedata.normalize("NFD", texto)
    sem_acento = "".join(c for c in sem_acento if unicodedata.category(c) != "Mn")
    return "".join(c for c in sem_acento.lower() if c in ALFABETO)


class Pontuador:
    """Nota de 'parece português' de um texto: soma do log da frequência de cada grupo de 4 letras."""

    def __init__(self, caminho=TABELA):
        dados = json.loads(Path(caminho).read_text(encoding="utf-8"))
        quad = dados["quadgramas"]
        total = sum(quad.values())
        self.log = {q: math.log10(n / total) for q, n in quad.items()}
        self.piso = math.log10(0.01 / total)

    def nota(self, texto):
        log, piso = self.log, self.piso
        return sum(log.get(texto[i:i + 4], piso) for i in range(len(texto) - 3))

    def nota_por_letra(self, texto):
        n = max(1, len(texto) - 3)
        return self.nota(texto) / n


# ---------------------------------------------------------------- cifrar (para demonstrar e testar)

def cifrar(texto, homofonos=1, semente=7):
    """Cifra um texto: cada letra vira um número de 2 dígitos; com homofonos>1, letras comuns ganham
    mais de um número. Devolve (lista de sinais, chave {sinal: letra})."""
    rnd = random.Random(semente)
    letras = normaliza(texto)
    usadas = sorted(set(letras))
    # quantos sinais cada letra ganha: 1 para as raras, até `homofonos` para as mais comuns
    maior = max(FREQ_PT[c] for c in usadas)
    qtd = {c: max(1, round(homofonos * FREQ_PT[c] / maior)) for c in usadas}
    numeros = [f"{n:02d}" for n in range(10, 100)]
    if sum(qtd.values()) > len(numeros):
        raise ValueError("homofonos demais para 90 números de dois dígitos")
    rnd.shuffle(numeros)
    sinais_da = {}
    chave = {}
    for c in usadas:
        sinais_da[c] = [numeros.pop() for _ in range(qtd[c])]
        for s in sinais_da[c]:
            chave[s] = c
    cifra = [rnd.choice(sinais_da[c]) for c in letras]
    return cifra, chave


# ---------------------------------------------------------------- decifrar

def _palpite_inicial(simbolos, contagem, rnd):
    """Sinal mais frequente recebe letra mais frequente, com um pouco de sorteio."""
    ordem = sorted(simbolos, key=lambda s: -contagem[s])
    letras = sorted(FREQ_PT, key=lambda c: -FREQ_PT[c])
    palpite = {}
    for i, s in enumerate(ordem):
        palpite[s] = letras[i % len(letras)] if rnd.random() < 0.7 else rnd.choice(letras[:12])
    return palpite


def decifrar(sinais, pontuador, fixos=None, passos=40000, semente=1, temp_inicial=None, peso_freq=None,
             homofonica=None):
    """Uma rodada de recozimento simulado. `fixos` = {sinal: letra} que você já conhece (chave parcial).
    Padrão (homofonica=True): vários sinais podem ser a mesma letra; a nota também cobra que a frequência
    das letras lidas pareça a do português, senão a busca enche o texto de 'eseses'. Serve também para a
    cifra simples. homofonica=False: cada sinal é uma letra diferente (só troca letras entre sinais).
    Devolve (chave encontrada, texto, nota por letra)."""
    fixos = {s: l.lower() for s, l in (fixos or {}).items()}
    rnd = random.Random(semente)
    simbolos = sorted(set(sinais))
    contagem = {s: 0 for s in simbolos}
    for s in sinais:
        contagem[s] += 1
    idx = {s: i for i, s in enumerate(simbolos)}
    seq = [idx[s] for s in sinais]
    pos = [[] for _ in simbolos]
    for p, i in enumerate(seq):
        pos[i].append(p)
    if homofonica is None:
        homofonica = True
    letras = list(FREQ_PT)

    if homofonica:
        palpite = _palpite_inicial(simbolos, contagem, rnd)
        palpite.update({s: l for s, l in fixos.items() if s in idx})
    else:
        presos = {fixos[s] for s in fixos if s in idx}
        sobra = [c for c in sorted(FREQ_PT, key=lambda c: -FREQ_PT[c]) if c not in presos]
        palpite = {}
        for s in sorted(simbolos, key=lambda s: -contagem[s]):
            palpite[s] = fixos[s] if s in fixos else sobra.pop(0)
    chave = [palpite[s] for s in simbolos]
    livres = [i for i, s in enumerate(simbolos) if s not in fixos]
    if not livres:
        texto = "".join(chave[i] for i in seq)
        return dict(zip(simbolos, chave)), texto, pontuador.nota_por_letra(texto)

    log, piso = pontuador.log, pontuador.piso
    n = len(seq)
    txt = [chave[i] for i in seq]
    esperado = {c: max(FREQ_PT[c] / 100 * n, 0.5) for c in letras}
    lam = (peso_freq if peso_freq is not None else 1.0) if homofonica else 0.0
    obs = {c: 0 for c in letras}
    for c in txt:
        obs[c] += 1

    def soma(inicios):
        return sum(log.get("".join(txt[k:k + 4]), piso) for k in inicios)

    def pena(c):
        return (obs[c] - esperado[c]) ** 2 / esperado[c]

    def inicios_de(ps):
        afetados = set()
        for p in ps:
            for k in range(max(0, p - 3), min(p, n - 4) + 1):
                afetados.add(k)
        return afetados

    atual = soma(range(n - 3)) - lam * sum(pena(c) for c in letras)
    melhor, melhor_chave = atual, chave[:]
    t0 = temp_inicial if temp_inicial is not None else max(1.0, 0.02 * n)
    pesos = [FREQ_PT[c] for c in letras]

    for passo in range(passos):
        t = t0 * (1 - passo / passos) + 1e-3
        a = rnd.choice(livres)
        if homofonica:
            if rnd.random() < 0.5 and len(livres) > 1:
                b = rnd.choice(livres)
                if chave[a] == chave[b]:
                    continue
                mudou = [(a, chave[b]), (b, chave[a])]
            else:
                nova = rnd.choices(letras, pesos)[0]
                if nova == chave[a]:
                    continue
                mudou = [(a, nova)]
        else:
            usadas = set(chave)
            fora = [c for c in letras if c not in usadas]
            if fora and rnd.random() < 0.2:
                mudou = [(a, rnd.choice(fora))]
            else:
                b = rnd.choice(livres)
                if a == b:
                    continue
                mudou = [(a, chave[b]), (b, chave[a])]
        ps = [p for i, _ in mudou for p in pos[i]]
        afetados = inicios_de(ps)
        tocadas = {chave[i] for i, _ in mudou} | {l for _, l in mudou}
        antes = soma(afetados) - lam * sum(pena(c) for c in tocadas)
        velhas = [(i, chave[i]) for i, _ in mudou]
        for i, l in mudou:
            k = len(pos[i])
            obs[chave[i]] -= k
            obs[l] += k
            chave[i] = l
            for p in pos[i]:
                txt[p] = l
        delta = soma(afetados) - lam * sum(pena(c) for c in tocadas) - antes
        if delta >= 0 or rnd.random() < math.exp(delta / t):
            atual += delta
            if atual > melhor:
                melhor, melhor_chave = atual, chave[:]
        else:
            for i, l in reversed(velhas):
                k = len(pos[i])
                obs[chave[i]] -= k
                obs[l] += k
                chave[i] = l
                for p in pos[i]:
                    txt[p] = l

    texto = "".join(melhor_chave[i] for i in seq)
    return dict(zip(simbolos, melhor_chave)), texto, pontuador.nota_por_letra(texto)


def conferir(sinais, pontuador, fixos=None, rodadas=4, passos=40000, semente=1, homofonica=True):
    """Roda `rodadas` vezes com sementes diferentes, fica com a de melhor nota e conta quantas rodadas
    chegaram no mesmo texto (95% das letras iguais ou mais). Várias rodadas independentes no mesmo texto =
    leitura estável; cada uma num texto diferente = desconfie."""
    resultados = [decifrar(sinais, pontuador, fixos, passos, semente + r, homofonica=homofonica)
                  for r in range(rodadas)]
    resultados.sort(key=lambda r: -r[2])
    chave, texto, nota = resultados[0]
    concord = []
    for _, outro, _ in resultados[1:]:
        iguais = sum(1 for x, y in zip(texto, outro) if x == y)
        concord.append(iguais / max(1, len(texto)))
    iguais_ao_melhor = 1 + sum(1 for c in concord if c >= 0.95)
    curto = len(sinais) < MINIMO_SINAIS
    if rodadas > 1 and iguais_ao_melhor >= max(2, rodadas // 2 + 1):
        # texto curto: rodadas podem concordar num texto errado (medido: 233 sinais, 45% certo)
        situacao = "parcial" if curto else "estavel"
    elif any(c >= 0.7 for c in concord):
        situacao = "parcial"
    else:
        situacao = "instavel"
    return {
        "texto": texto,
        "chave": chave,
        "nota_por_letra": round(nota, 3),
        "rodadas": rodadas,
        "rodadas_no_mesmo_texto": iguais_ao_melhor,
        "concordancia": [round(c, 3) for c in concord],
        "situacao": situacao,
        "sinais": len(sinais),
        "texto_curto": curto,
    }


def acerto(texto_lido, texto_original):
    a, b = normaliza(texto_lido), normaliza(texto_original)
    return sum(1 for x, y in zip(a, b) if x == y) / max(1, len(b))


# ---------------------------------------------------------------- linha de comando

def _le_sinais(caminho):
    return Path(caminho).read_text(encoding="utf-8").split()


def _le_chave(txt):
    fixos = {}
    if not txt:
        return fixos
    for par in txt.replace(";", ",").split(","):
        par = par.strip()
        if not par:
            continue
        s, _, l = par.partition("=")
        l = normaliza(l)
        if not s.strip() or len(l) != 1:
            raise SystemExit(f"chave inválida: {par!r} (use sinal=letra, ex.: 12=a)")
        fixos[s.strip()] = l
    return fixos


def _blocos(texto, largura=60):
    return "\n".join(texto[i:i + largura] for i in range(0, len(texto), largura))


def _relatorio(res, original=None):
    linhas = ["Leitura mais provável:", _blocos(res["texto"]), ""]
    linhas.append(f"Rodadas independentes: {res['rodadas']} · chegaram no mesmo texto: "
                  f"{res['rodadas_no_mesmo_texto']} de {res['rodadas']}")
    if res.get("texto_curto"):
        linhas.append(f"Texto curto ({res['sinais']} sinais, menos de {MINIMO_SINAIS}): mesmo com rodadas iguais, "
                      "a leitura pode estar errada. Use um texto maior ou dê letras que você já sabe (--chave).")
    if res["situacao"] == "estavel":
        linhas.append("Leitura ESTÁVEL: rodadas que começaram de pontos diferentes chegaram no mesmo texto. "
                      "Ainda assim, confira o sentido.")
    elif res["situacao"] == "parcial" and res.get("texto_curto") and res["rodadas_no_mesmo_texto"] * 2 > res["rodadas"]:
        linhas.append("Leitura PARCIAL: as rodadas concordaram, mas o texto é curto demais para garantir a leitura.")
    elif res["situacao"] == "parcial":
        linhas.append("Leitura PARCIAL: as rodadas não fecham numa leitura confiável. Use mais texto, rode com "
                      "mais passos (--passos) ou dê letras que você já sabe (--chave).")
    else:
        linhas.append("Leitura INSTÁVEL: cada rodada leu uma coisa. Texto curto demais, cifra de outro tipo "
                      "ou outra língua.")
    if original is not None:
        linhas.append(f"Acerto contra o texto original (só na demonstração): {acerto(res['texto'], original):.0%}")
    return "\n".join(linhas)


DEMO = (
    "A reuniao com o fornecedor ficou para quinta feira as dez horas. Leve o contrato impresso, "
    "a planilha dos pedidos atrasados e a lista das notas que ainda nao chegaram. Se ele pedir um "
    "desconto maior, diga que so fechamos depois de ver o novo prazo de entrega por escrito. "
    "Avise o financeiro antes de sair e mande uma mensagem quando terminar a conversa. "
    "Na sexta, a gente revisa tudo junto e decide se vale renovar com ele por mais um ano."
)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Decifrador local de cifra de substituição em português.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("demo", help="cifra um texto de exemplo e decifra de volta, mostrando o acerto")
    d.add_argument("--homofonos", type=int, default=2)
    d.add_argument("--semente", type=int, default=7)
    d.add_argument("--passos", type=int, default=40000)

    c = sub.add_parser("cifrar", help="cifra um arquivo de texto (para treinar)")
    c.add_argument("arquivo")
    c.add_argument("--homofonos", type=int, default=1)
    c.add_argument("--semente", type=int, default=7)
    c.add_argument("--chave-saida")

    x = sub.add_parser("decifrar", help="decifra um arquivo de sinais separados por espaço")
    x.add_argument("arquivo")
    x.add_argument("--chave", default="", help='letras já conhecidas, ex.: "12=a,47=e"')
    x.add_argument("--rodadas", type=int, default=4)
    x.add_argument("--simples", action="store_true", help="cada sinal é uma letra diferente")
    x.add_argument("--passos", type=int, default=40000)
    x.add_argument("--semente", type=int, default=1)
    x.add_argument("--json", action="store_true")

    a = ap.parse_args(argv)
    if a.cmd == "cifrar":
        sinais, chave = cifrar(Path(a.arquivo).read_text(encoding="utf-8"), a.homofonos, a.semente)
        print(" ".join(sinais))
        if a.chave_saida:
            Path(a.chave_saida).write_text(",".join(f"{s}={l}" for s, l in sorted(chave.items())) + "\n",
                                           encoding="utf-8")
        return 0

    pont = Pontuador()
    if a.cmd == "demo":
        sinais, chave = cifrar(DEMO, a.homofonos, a.semente)
        print(f"Cifra de exemplo: {len(sinais)} sinais, {len(set(sinais))} sinais diferentes.")
        print("Começo da cifra:", " ".join(sinais[:20]), "...\n")
        res = conferir(sinais, pont, rodadas=4, passos=a.passos)
        print(_relatorio(res, DEMO))
        return 0

    sinais = _le_sinais(a.arquivo)
    res = conferir(sinais, pont, _le_chave(a.chave), a.rodadas, a.passos, a.semente,
                  homofonica=not a.simples)
    if a.json:
        print(json.dumps(res, ensure_ascii=False))
    else:
        print(_relatorio(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())

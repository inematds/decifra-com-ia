#!/usr/bin/env python3
"""Gera dados/quadgramas-pt.json: a tabela de frequência de grupos de 4 letras do português.

Uso: python3 ferramentas/gera_tabela.py <arquivo.txt> [<arquivo.txt> ...]

Lê textos em português, tira acentos e tudo que não é letra, conta os grupos de 4 letras
seguidas e grava só a contagem (o texto original não vai para o repositório).
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from decifra import normaliza  # noqa: E402

MINIMO = 2  # grupo que apareceu só uma vez é ruído


def main(arquivos):
    cont = Counter()
    total_letras = 0
    for arq in arquivos:
        txt = normaliza(Path(arq).read_text(encoding="utf-8", errors="ignore"))
        total_letras += len(txt)
        for i in range(len(txt) - 3):
            cont[txt[i:i + 4]] += 1
    tabela = {q: n for q, n in cont.items() if n >= MINIMO}
    saida = Path(__file__).resolve().parent.parent / "dados" / "quadgramas-pt.json"
    saida.write_text(json.dumps({"letras_lidas": total_letras, "quadgramas": tabela},
                                ensure_ascii=False, separators=(",", ":"), sort_keys=True))
    print(f"{len(arquivos)} arquivos, {total_letras} letras, {len(tabela)} grupos -> {saida}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])

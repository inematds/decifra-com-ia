# Playbook — construir o Decifra com IA do zero

Da pasta vazia ao decifrador funcionando, com testes. Tempo: ~1 hora com o Claude Code ou o Codex.

## 1. Pastas

```text
decifra-com-ia/
├── decifra.py                 # o programa
├── dados/quadgramas-pt.json   # tabela do português (gerada no passo 3)
├── ferramentas/gera_tabela.py # monta a tabela
├── exemplos/                  # recado, cifra, chave
└── tests/test_decifra.py      # testes
```

```bash
mkdir -p decifra-com-ia/{dados,ferramentas,exemplos,tests} && cd decifra-com-ia && git init
```

## 2. As peças do `decifra.py`

| Função | Faz |
|---|---|
| `normaliza(texto)` | minúsculas, sem acento, só a–z |
| `Pontuador` | carrega a tabela; `nota(texto)` = soma de log10(frequência) de cada grupo de 4 letras; grupo nunca visto vale um piso baixo |
| `cifrar(texto, homofonos, semente)` | cada letra vira número de 2 dígitos; letras comuns ganham até `homofonos` números |
| `decifrar(sinais, pontuador, fixos, passos, semente)` | uma rodada de recozimento simulado |
| `conferir(...)` | N rodadas com sementes diferentes; conta quantas chegam no mesmo texto |
| `main()` | comandos `demo`, `cifrar`, `decifrar` |

Prompt para a IA escrever o `decifrar`:

```text
Escreva decifrar(sinais, pontuador, fixos, passos, semente) em Python puro. Estado: uma letra para cada sinal
distinto; sinais em `fixos` nunca mudam. A cada passo: com 50% troca as letras de dois sinais, senão sorteia uma
letra nova para um sinal (pesos pela frequência do português). Calcule só a diferença de nota nos grupos de 4
letras que tocam as posições mudadas. Some à nota uma penalidade lambda * qui-quadrado entre a contagem das
letras lidas e a esperada no português (sem isso a busca enche o texto de "eseses"). Aceite se melhorou ou com
probabilidade exp(delta/T), T caindo linear de 0,02*n até ~0. Guarde a melhor chave. Semente fixa: resultado
reproduzível.
```

## 3. A tabela do português

Junte texto corrido em português (1 milhão de letras ou mais; quanto mais variado, melhor) e rode:

```bash
python3 ferramentas/gera_tabela.py textos/*.txt
```

Só a contagem vai para o repositório. Grupo que apareceu uma vez é descartado (ruído).

## 4. Testes

```bash
python3 -m unittest discover -s tests -v
```

O que testar (todos com semente fixa): a chave reconstrói o texto; cifra simples ≥95% de acerto; cifra com mais
de 26 sinais ≥90% e situação ESTÁVEL; letras fixas continuam fixas; texto curto (uma frase) não chega a 90%;
duas chamadas com sementes diferentes concordam em ≥95%. Use um texto de teste que não esteja na tabela, com
~500 letras ou mais: com ~230 letras e 4 números por letra comum a leitura já falha.

## 5. Diagrama

```text
recado ──cifrar──▶ sinais ──┬─ rodada 1 ─┐
                            ├─ rodada 2 ─┤
 letras conhecidas (--chave)├─ rodada 3 ─┼─▶ melhor nota + quantas concordam ──▶ ESTÁVEL / PARCIAL / INSTÁVEL
                            └─ rodada 4 ─┘
```

## 6. Guia

O guia (`guia/`) segue o padrão INEMA de guia de projeto, publicado pelo GitHub Pages via Actions
(`.github/workflows/pages.yml`).

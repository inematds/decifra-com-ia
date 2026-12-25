# Decifra com IA

[![Decifra com IA: a carta que ficou 217 anos sem ser lida](guia/assets/banner.jpg)](https://inematds.github.io/decifra-com-ia/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

🎬 Vídeo: https://youtube.com/shorts/HMcj44uK7-A

## O que é

Uma carta cifrada do exército de Napoleão, de 1809, ficou 217 anos sem ser lida, até um engenheiro lê-la com a IA
em cerca de seis horas e conferir cada número. O Decifra com IA é um kit grátis para quem quer entender esse
método com as próprias mãos: você escreve um recado, o kit troca as letras por números, e o programa descobre as
letras de volta por tentativa e erro veloz, em várias rodadas que se conferem. Vem junto um checklist para usar a
mesma lição com a IA no dia a dia: pergunta certa e resposta conferida. Roda no seu computador, sem internet e sem
API; precisa só do Python 3.8 ou mais novo.

## 📖 Guia de uso

Guia completo (landing + passo a passo, sem nada técnico): **https://inematds.github.io/decifra-com-ia/guia/**

- Checklist de conferência (pergunta certa + resposta conferida): [CHECKLIST.md](CHECKLIST.md)
- Construir do zero: [PLAYBOOK.md](PLAYBOOK.md)

## Para começar sem programar

Abra o Claude Code ou o Codex numa pasta sua e cole:

```text
Leia o repositório https://github.com/inematds/decifra-com-ia (o README, o CHECKLIST.md e o decifra.py). Me explique em linguagem simples o que ele faz e o que não faz. Não instale nem mude nada antes do meu sim. Com o meu sim: baixe o kit numa pasta minha, rode os testes e me mostre que passaram. Depois rode a demonstração e me explique o relatório. Em seguida, me peça um recado em português de umas oito a dez frases, com pelo menos 300 letras (o kit só traz a tabela do português), cifre com o kit, decifre de volta e me mostre quantas letras acertou e quantas rodadas chegaram no mesmo texto. Por fim, use o CHECKLIST.md comigo na próxima vez que eu pedir para você ler um documento difícil: me mostre de onde veio cada resposta e como eu confiro.
```

## O que ele não faz

- Não lê a carta de 1809, foto de documento nem letra de mão: os sinais entram como texto, separados por espaço.
- Não descobre sinal que vale uma palavra inteira (a carta tinha 29 assim).
- Não abre senha, celular nem arquivo protegido: a criptografia de hoje é outra coisa. O kit trata de cifras de
  substituição, do tipo das cartas antigas e dos passatempos.
- Não garante a leitura: mostra a mais provável e se rodadas independentes concordam. Conferir o sentido é com você.
- Com pouco texto (menos de 300 sinais) ele nunca diz ESTÁVEL: rodadas podem concordar numa leitura errada (medido: 233 sinais, 45% certo).

## Quanto custa

O guia e o kit são grátis, e o decifrador roda no seu computador sem cobrar nada por uso. Só o jeito mais fácil, com o Claude Code ou o Codex, usa a sua assinatura e gasta o limite do plano. Confira o preço no site oficial. Quem digita os comandos não precisa de IA.

- **🧠 IA:** Lê o kit, explica, instala com o seu sim e comenta o relatório. Também ajuda a ler documentos com o checklist. Tudo isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** Cifra o recado, testa as trocas de letras, compara as rodadas e mostra o relatório. Roda em Python, sem internet e sem gastar IA.

## O que vem no kit

Este kit serve para você ver, num recado seu, como o computador descobre as letras atrás dos sinais, e aprender a conferir a resposta da IA antes de acreditar. Para isso, você recebe:

**As peças principais**

- **[Cifrador de recados](decifra.py)**: troca cada letra do seu recado por números; as letras comuns podem ganhar mais de um. Se você pedir, guarda a chave.
- **[Decifrador](decifra.py)**: testa milhares de trocas de letras e mostra a leitura mais provável. Aceita letras que você já sabe.
- **[Relatório de conferência](decifra.py)**: conta as rodadas com 95% ou mais das letras iguais às da melhor leitura e diz se ela é estável, parcial ou instável.
- **[Demonstração pronta](decifra.py)**: cifra um texto de exemplo, decifra de volta e mostra a porcentagem de letras certas.
- **[Checklist de conferência](CHECKLIST.md)**: mostra seis passos para perguntar melhor e conferir a resposta, e quando parar e chamar alguém.
- **[Pedido pronto para documentos](CHECKLIST.md)**: pede à IA o trecho de onde saiu cada resposta, o que ela leu, o que deduziu e dois jeitos de conferir.

**O que vem junto**

- **[Recado de exemplo](exemplos/)**: traz o mesmo recado em três formas: texto original, versão em números e chave com a letra de cada número.
- **[Tabela do português](dados/quadgramas-pt.json)**: guarda quantas vezes cada grupo de quatro letras apareceu em textos em português; o decifrador se guia por ela.
- **[Gerador de tabela](ferramentas/gera_tabela.py)**: conta os grupos de quatro letras dos textos que você der e grava uma tabela nova no lugar da atual.
- **[Testes automáticos](tests/test_decifra.py)**: confere em 12 testes se o programa cifra, decifra e trata texto curto como deveria.
- **[Playbook](PLAYBOOK.md)**: ensina a construir o decifrador do zero, com as pastas, as funções, um pedido para a IA e o que testar.

---

## Instalação técnica

### Pré-requisitos

- Python 3.8+ (só a biblioteca padrão; nenhuma dependência).
- Testado em Linux com Python 3.12, em 21/12/2026.

### Baixar

```bash
git clone https://github.com/inematds/decifra-com-ia.git
cd decifra-com-ia
```

### Usar

```bash
python3 decifra.py demo                         # cifra um recado de exemplo e decifra de volta, com o acerto
python3 decifra.py demo --homofonos 3           # letras comuns com até 3 números cada (mais difícil)
python3 decifra.py cifrar recado.txt --homofonos 2 --chave-saida chave.txt > cifra.txt
python3 decifra.py decifrar cifra.txt           # 4 rodadas independentes + relatório
python3 decifra.py decifrar cifra.txt --chave "39=o,85=a"   # letras que você já sabe ficam presas
python3 decifra.py decifrar cifra.txt --passos 100000 --rodadas 6 --json
```

O arquivo de cifra é texto: os sinais separados por espaço ou quebra de linha (números, letras ou símbolos).
`--simples` trata cada sinal como uma letra diferente (cifra simples); sem ele, vários sinais podem ser a mesma
letra (cifra homofônica, como a de 1809).

Saída de verdade com o exemplo da pasta `exemplos/` (347 sinais, 2 números para as letras comuns):

```text
Leitura mais provável:
areuniaodaassociacaodemoradoresmudouparaosalaodaigremanaterc
aseiraasseteemeiadanoitelesealistadasruassemiluminacaoeassot
...
Rodadas independentes: 4 · chegaram no mesmo texto: 4 de 4
Leitura ESTÁVEL: rodadas que começaram de pontos diferentes chegaram no mesmo texto. Ainda assim, confira o sentido.
```

Repare: "igrema" no lugar de "igreja", "asenida" no lugar de "avenida". A leitura é estável e ainda tem letras
raras trocadas. É a lição do kit: conferir o sentido. Com `--chave` para os sinais dessas letras, elas ficam certas.

| Situação | Quando |
|---|---|
| ESTÁVEL | mais da metade das rodadas (3 de 4) chegou no mesmo texto (95% das letras iguais) e o texto tem 300 sinais ou mais |
| PARCIAL | alguma rodada concorda em 70% ou mais |
| INSTÁVEL | cada rodada leu uma coisa: pouco texto, outro tipo de cifra ou outra língua |

### Como funciona por dentro

- `dados/quadgramas-pt.json`: quantas vezes cada grupo de 4 letras aparece no português (29.868 grupos, contados
  em ~1,5 milhão de letras de roteiros em português do INEMA; só a contagem vai no repositório).
- A nota de um texto é a soma do log da frequência de cada grupo de 4 letras, menos uma penalidade quando a
  frequência das letras lidas foge da do português (sem ela, a busca enche o texto de "eseses").
- Recozimento simulado: a cada passo troca a letra de um sinal (ou troca as letras de dois sinais), calcula só a
  diferença de nota nos trechos afetados e aceita a troca se melhorou ou, com probabilidade que cai ao longo da
  rodada, mesmo se piorou.
- `conferir` roda N vezes com sementes diferentes, fica com a de melhor nota e conta quantas chegaram no mesmo texto.

### Outra língua

Monte a tabela com textos na língua que você quer (quanto mais texto corrido, melhor):

```bash
python3 ferramentas/gera_tabela.py textos-em-frances.txt
```

Isso sobrescreve `dados/quadgramas-pt.json`; guarde uma cópia antes. A frequência das letras (`FREQ_PT` em
`decifra.py`) também é do português.

### Testes

```bash
python3 -m unittest discover -s tests -v
```

12 testes (~55 s): normalização, a chave reconstrói o texto, mais sinais que letras, cifra simples (≥95% de acerto),
cifra homofônica com mais de 26 sinais (≥90%), letras presas ficam presas, texto curto não engana nem sai ESTÁVEL, rodadas com
sementes diferentes concordam, chave inválida/válida e a demonstração.

### Arquivos

| Arquivo | O que é |
|---|---|
| `decifra.py` | o decifrador (cifrar, decifrar, conferir, demo) |
| `dados/quadgramas-pt.json` | tabela do português |
| `ferramentas/gera_tabela.py` | monta a tabela a partir de textos |
| `exemplos/` | recado, cifra e chave de exemplo |
| `CHECKLIST.md` | pergunta certa + resposta conferida, para usar com a IA |
| `PLAYBOOK.md` | construir o kit do zero |
| `guia/` | o guia (GitHub Pages), em PT, `en/` e `es/` |

## O processo, do início ao fim

Quem faz: 🧠 você numa sessão com a IA · ⚙️ script · 🤖 `claude -p` (não usado neste kit).

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Pedir à IA que leia o kit e explique (não muda nada sem o seu sim) | colar o pedido de "Para começar sem programar" | 🧠 |
| 2 | Baixar o kit | `git clone https://github.com/inematds/decifra-com-ia.git` | ⚙️ |
| 3 | Rodar os testes | `python3 -m unittest discover -s tests -v` | ⚙️ |
| 4 | Ver o método funcionando | `python3 decifra.py demo` | ⚙️ |
| 5 | Cifrar um recado seu | `python3 decifra.py cifrar recado.txt --homofonos 2 > cifra.txt` | ⚙️ |
| 6 | Decifrar e conferir as rodadas | `python3 decifra.py decifrar cifra.txt` | ⚙️ |
| 7 | Ler o relatório e conferir o sentido (letras que você sabe → `--chave`) | ler a saída | 🧠 |
| 8 | Levar a lição para a IA no dia a dia | `CHECKLIST.md` | 🧠 |
| 9 | (manutenção) Publicar mudança do guia | `git push` → GitHub Pages (Actions) publica `guia/` | ⚙️ |

## Três visões

- **Roadmap (entender):** o guia — https://inematds.github.io/decifra-com-ia/guia/
- **Playbook (construir do zero):** [PLAYBOOK.md](PLAYBOOK.md)
- **Kit (usar):** este repositório.

Kit educativo: mostra como se lê uma cifra de substituição antiga. Não serve para senha nem para criptografia moderna.

# Decifra com IA

[![Decifra com IA: the letter that went unread for 217 years](guia/assets/banner-en.jpg)](https://inematds.github.io/decifra-com-ia/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 English · 🇪🇸 [Español](README.es.md)**

🎬 Video: https://youtube.com/shorts/HMcj44uK7-A

## What it is

An encrypted letter from Napoleon’s army, written in 1809, went unread for 217 years. An engineer used AI to read it in about six hours and checked every number. Decifra com IA is a free kit for trying the method yourself: you write a short message, the kit replaces the letters with numbers, and the program recovers the letters through rapid trial and error across several runs whose results are compared. It also comes with a checklist for applying the same lesson to everyday AI use: ask the right question and verify the answer. It runs on your computer without internet access or an API and requires only Python 3.8 or later.

## 📖 User guide

Complete guide (landing page and nontechnical walkthrough) — **https://inematds.github.io/decifra-com-ia/guia/en/**

- Verification checklist (ask the right question and verify the answer) — [CHECKLIST.md](CHECKLIST.md) (in Portuguese)
- Build from scratch — [PLAYBOOK.md](PLAYBOOK.md) (in Portuguese)

## Getting started without coding

Open Claude Code or Codex in a folder of your own and paste the following:

```text
Read the repository at https://github.com/inematds/decifra-com-ia (the README, CHECKLIST.md, and decifra.py). Explain in plain language what it does and what it doesn't do. Don't install or change anything until I say yes. Once I say yes, download the kit into a folder of mine, run the tests, and show me that they passed. Then run the demo and explain the report. Next, ask me for a message in Portuguese of about eight to ten sentences, at least 300 letters (the kit only includes the Portuguese table), encrypt it with the kit, decrypt it, and show me how many letters were correct and how many runs returned the same text. Finally, use CHECKLIST.md with me the next time I ask you to read a difficult document. Show me where each answer came from and how I can verify it.
```

## What it doesn’t do

- It can’t read the 1809 letter, document photos, or handwriting. It takes symbols as text separated by spaces.
- It can’t identify symbols that stand for whole words (the letter had 29 of these).
- It can’t unlock passwords, phones, or protected files. The kit handles substitution ciphers of the kind found in old letters and puzzles.
- It can’t guarantee a correct reading. It shows the most likely reading and whether independent runs agree. You check whether the result makes sense.
- With short texts (fewer than 300 symbols) it never says STABLE (ESTÁVEL): runs can agree on a wrong reading (measured: 233 symbols, 45% correct).

## How much it costs

The guide and the kit are free, and the decoder runs on your computer with no usage fees. Only the easiest setup, with Claude Code or Codex, uses your subscription and counts toward your plan's limit. Check the price on the official website. If you type the commands yourself, you don't need AI.

- **🧠 AI:** Reads the kit, explains it, installs it with your permission, and comments on the report. It also helps you read documents with the checklist. All of this counts toward your plan's limit.
- **⚙️ Software, no AI:** Encodes the message, tests the letter substitutions, compares the rounds, and shows the report. It runs in Python, with no internet connection and no AI usage.

## What’s in the kit

This kit helps you see how a program works out which letters the signs in your own message stand for and learn how to check an AI answer before you trust it. Here’s what you get:

**Main tools**

- **[Message encryptor](decifra.py)**: replaces each letter in your message with a number. Common letters can each have more than one number. It saves the key if you ask.
- **[Decoder](decifra.py)**: tries thousands of letter swaps and shows the most likely reading. You can enter letters you already know.
- **[Verification report](decifra.py)**: counts how many rounds match at least 95% of the letters in the best reading and rates the result as STABLE, PARTIAL, or UNSTABLE.
- **[Ready-to-run demo](decifra.py)**: encrypts a sample message, decrypts it, and shows what percentage of letters the decoder got right.
- **[Verification checklist (in Portuguese)](CHECKLIST.md)**: gives you six steps for asking better questions and checking the answer, and tells you when to stop and ask someone for help.
- **[Ready-to-use prompt for documents (in Portuguese)](CHECKLIST.md)**: asks the AI to show the passage behind each answer, explain what it read and what it inferred, and suggest two ways to check the answer.

**What else is included**

- **[Sample message](exemplos/)**: provides the original message, its version in numbers, and the key that shows which letter each number stands for.
- **[Portuguese frequency table](dados/quadgramas-pt.json)**: records how often each group of four letters appeared in Portuguese texts. The decoder uses these counts to score its guesses.
- **[Frequency table generator](ferramentas/gera_tabela.py)**: counts groups of four letters in the texts you provide and replaces the current table with a new one.
- **[Automated tests](tests/test_decifra.py)**: runs 12 tests to check that the program encrypts and decrypts messages and handles short texts as expected.
- **[Playbook (in Portuguese)](PLAYBOOK.md)**: shows you how to build the decoder from scratch, including how to organize the folders, which functions to write, what to ask the AI, and what to test.

---

## Technical setup

### Prerequisites

- Python 3.8+ (standard library only, no dependencies).
- Tested on Linux with Python 3.12 on December 21, 2026.

### Download

```bash
git clone https://github.com/inematds/decifra-com-ia.git
cd decifra-com-ia
```

### Usage

```bash
python3 decifra.py demo                         # encrypts a sample message and decrypts it back, showing the accuracy
python3 decifra.py demo --homofonos 3           # common letters with up to 3 numbers each (harder)
python3 decifra.py cifrar recado.txt --homofonos 2 --chave-saida chave.txt > cifra.txt
python3 decifra.py decifrar cifra.txt           # 4 independent runs + report
python3 decifra.py decifrar cifra.txt --chave "39=o,85=a"   # letters you already know stay locked
python3 decifra.py decifrar cifra.txt --passos 100000 --rodadas 6 --json
```

The ciphertext file is plain text. Its tokens (numbers, letters, or symbols) are separated by spaces or line breaks.
With `--simples`, every token maps to a different letter (simple substitution). With the default settings, several tokens can map to the same letter (homophonic substitution, as in the 1809 letter).

The program prints its report in Portuguese: ESTÁVEL = STABLE, PARCIAL = PARTIAL, INSTÁVEL = UNSTABLE. The kit ships only the Portuguese table, so the practice message must be in Portuguese (see "Using another language" to build a table for yours).

Actual output using the example in `exemplos/` (347 symbols, 2 numbers for common letters):

```text
Leitura mais provável:
areuniaodaassociacaodemoradoresmudouparaosalaodaigremanaterc
aseiraasseteemeiadanoitelesealistadasruassemiluminacaoeassot
...
Rodadas independentes: 4 · chegaram no mesmo texto: 4 de 4
Leitura ESTÁVEL: rodadas que começaram de pontos diferentes chegaram no mesmo texto. Ainda assim, confira o sentido.
```

Notice “igrema” where the text should read “igreja” and “asenida” where it should read “avenida.” The reading is stable and still gets some rare letters wrong. That’s the lesson of the kit: check whether the result makes sense. Use `--chave` to set the correct letters for those symbols.

| Status | When it applies |
|---|---|
| STABLE | More than half the runs (3 of 4) reached the same text (95% of letters match) and the text has 300 symbols or more |
| PARTIAL | At least one run agrees at 70% or more |
| UNSTABLE | The runs produced different readings because the text may be too short, use a different kind of cipher, or be in another language |

### How it works

- `dados/quadgramas-pt.json` records how often each group of 4 letters appears in Portuguese (29,868 groups counted in ~1.5 million letters from INEMA’s Portuguese scripts. The repository contains only the counts).
- A text’s score is the sum of the log frequencies of its groups of 4 letters, minus a penalty when the decoded letter frequencies diverge from those of Portuguese. Without the penalty, the search fills the text with sequences such as “eseses.”
- Simulated annealing changes the letter assigned to one symbol or swaps the letters assigned to two symbols at each step. It calculates the score difference only for the affected parts and accepts the change if the score improves. It can also accept a worse score with a probability that decreases during the run.
- `conferir` runs N times with different seeds, keeps the highest-scoring result, and counts how many runs reached the same text.

### Using another language

Build the table from texts in the language you want. More continuous prose gives better results.

```bash
python3 ferramentas/gera_tabela.py textos-em-frances.txt
```

This overwrites `dados/quadgramas-pt.json`, so keep a copy first. The letter frequencies (`FREQ_PT` in `decifra.py`) are also based on Portuguese.

### Tests

```bash
python3 -m unittest discover -s tests -v
```

The 12 tests (~55 s) cover normalization, reconstructing text from the key, handling more symbols than letters, simple substitution (≥95% accuracy), homophonic substitution with more than 26 symbols (≥90%), keeping fixed letters in place, flagging short text and never calling it STABLE, agreement between runs with different seeds, invalid and valid keys, and the demo.

### Files

| File | Purpose |
|---|---|
| `decifra.py` | The cipher program (`cifrar`, `decifrar`, `conferir`, `demo`) |
| `dados/quadgramas-pt.json` | Portuguese frequency table |
| `ferramentas/gera_tabela.py` | Builds the frequency table from text files |
| `exemplos/` | Example message, ciphertext, and key |
| `CHECKLIST.md` | Checklist for asking the right question and verifying AI answers |
| `PLAYBOOK.md` | Instructions for building the kit from scratch |
| `guia/` | The GitHub Pages guide in Portuguese, `en/`, and `es/` |

## The process from start to finish

Who does each step — 🧠 you in a session with AI · ⚙️ script · 🤖 `claude -p` (unused in this kit).

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Ask the AI to read and explain the kit and wait for your approval before making changes | Paste the prompt from “Getting started without coding” | 🧠 |
| 2 | Download the kit | `git clone https://github.com/inematds/decifra-com-ia.git` | ⚙️ |
| 3 | Run the tests | `python3 -m unittest discover -s tests -v` | ⚙️ |
| 4 | See the method in action | `python3 decifra.py demo` | ⚙️ |
| 5 | Encrypt a message of your own | `python3 decifra.py cifrar recado.txt --homofonos 2 > cifra.txt` | ⚙️ |
| 6 | Decipher the message and compare the runs | `python3 decifra.py decifrar cifra.txt` | ⚙️ |
| 7 | Read the report and check whether the result makes sense (use `--chave` for letters you already know) | Read the output | 🧠 |
| 8 | Apply the lesson to everyday AI use | `CHECKLIST.md` | 🧠 |
| 9 | Publish a change to the guide (maintenance) | `git push` → GitHub Pages (Actions) publishes `guia/` | ⚙️ |

## Three ways to use the project

- **Roadmap (understand)** — the guide at https://inematds.github.io/decifra-com-ia/guia/en/
- **Playbook (build from scratch)** — [PLAYBOOK.md](PLAYBOOK.md) (in Portuguese)
- **Kit (use)** — this repository.

This educational kit shows how to read a historical substitution cipher. It cannot recover passwords or decipher modern encryption.
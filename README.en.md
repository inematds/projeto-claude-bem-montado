# Projeto Claude Bem Montado

[![Projeto Claude Bem Montado](guia/assets/banner-en.jpg)](https://inematds.github.io/projeto-claude-bem-montado/guia/en/)

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

## What it is

You want to start a prompt without typing the same background every time. Projeto Bem Montado is a kit for anyone who repeats tasks in Claude. You answer a set of questions, get editable instructions, and choose which documents Claude will consult. The checker flags possible problems, and the scoring guide helps you judge each response. Use a computer with Python to generate the materials.

[User guide and roadmap](https://inematds.github.io/projeto-claude-bem-montado/guia/en/) · [Build from scratch](PLAYBOOK.en.md)

### Getting started prompt

> Read the repository at https://github.com/inematds/projeto-claude-bem-montado. Explain in English how the kit turns a recurring task into instructions and files. Show me the small business example. Before changing any files, confirm the folder and the task with me. Once I approve, run the local tests, generate the kit, and open the instructions, inventory, questions, and rubric. Help me choose the approved materials. I’ll use my Claude account to test the response. If I have access to the beta, show me the coordinator exercise and how to check each result.

---

Requires Python 3.9 or later. The generator and checker run locally and use only the Python standard library. “Model” means an editable set of fictional documents.

[Build from scratch](PLAYBOOK.en.md) · [Test results from 22/12/2026](bancada/RESULTADO.md)

## How much it costs

The guide and the kit are free, and generating and checking the files on your computer doesn't use any AI. To test in Claude, you use your account's limit. The classic Project works on the free plan. The beta depends on your account and plan: check the price on the official site.

- **🧠 AI:** Claude answers the test questions and handles your tasks. Each response uses your plan's limit. If an assistant in the terminal builds the kit, that uses it too.
- **⚙️ Software, no AI:** The interview, file creation, the checker, and the program's tests run on Python on your computer, without using any AI.

## What’s in the kit

This kit helps you set up a Project in Claude without repeating the background in every request and check what you prepared; the interview, templates, and generated files are in Portuguese. Here’s what you get:

**The main pieces**

- **[Interview that generates the kit](projeto.py)**: asks in Portuguese about your profession, task, tone, and limits, then creates a folder with instructions and documents in Portuguese for you to edit.
- **[Instructions checker](projeto.py)**: counts characters, flags the same action marked with both “Sempre” and “Nunca,” and warns you if it can't find an example with “Entrada:” and “Resposta:”.
- **[Template for teachers](modelos/professor/modelo.json)**: gives you, in Portuguese, a fictional lesson review case with rules, an example, and five test questions with expected answers.
- **[Template for small businesses](modelos/pequeno-comercio/modelo.json)**: gives you, in Portuguese, a fictional stationery store that drafts customer service replies, with rules, an example, and five test questions.
- **[Template for content creators](modelos/criador-conteudo/modelo.json)**: gives you, in Portuguese, a fictional gardening channel that drafts posts, with rules, an example, and five test questions.
- **[Documents in three versions](modelos/pequeno-comercio/politica-v2.md)**: show, in Portuguese, an archived rule, an approved one, and a draft, so you can test whether Claude uses the right version.
- **[Rubric and beta prompt](projeto.py)**: come in Portuguese with the generated kit: a table for scoring responses and an exercise with two separate tasks.

**What else is included**

- **[Guidance for classic and beta](PROJETOS-CLAUDE.en.md)**: explains where to put instructions and documents in each type of Project, based on the official documentation.
- **[Setup playbook](PLAYBOOK.en.md)**: walks you step by step from an empty folder to your first kit, generated, checked, and ready to test in Claude.
- **[A completed comparison (in Portuguese)](bancada/RESULTADO.md)**: shows a test between generic instructions and ones built with the kit, with full responses, the rubric, and the result: a tie.
- **[Program tests](tests/test_projeto.py)**: check on your computer that the interview, file generation, and checker work, without using AI.

## Installation

In an empty folder, clone the repository with Git and check the CLI help.

```sh
git clone https://github.com/inematds/projeto-claude-bem-montado.git
cd projeto-claude-bem-montado
python3 projeto.py --ajuda
```

The help output should show the `gerar` and `conferir` commands. If you already have the repository folder, open a terminal there and start with the help command.

## The process from start to finish

1. 🧠 **You** — Run `python3 projeto.py --ajuda` and choose teacher, small business, or content creator.
2. ⚙️ **Script** — Run `python3 projeto.py gerar --saida saidas/primeiro`. Enter the model identifier (`professor`, `pequeno-comercio`, `criador-conteudo`) and provide the profession, recurring task, tone, and what to never do. Press Enter to accept the displayed suggestion. All fields are required. To paste multiple lines, type `::`, paste the text, and finish with a line containing only `.`. Reaching EOF before completion cancels the operation with an error.
3. 🧠 **You** — Review the generated files with `cat saidas/primeiro/01-instrucoes.md` and `cat saidas/primeiro/02-conhecimento.md`. Edit the fictional documents and keep the inventory, example, and tests consistent with the task.
4. ⚙️ **Script** — Run `python3 projeto.py conferir saidas/primeiro/01-instrucoes.md --limiar-editorial 6000`.
5. ⚙️ **Script** — Verify the kit with `python3 -m unittest discover -s tests -v`. The suite includes unit tests and runs the CLI in real subprocesses without AI.
6. 🧠 **You** — Paste the contents of `01-instrucoes.md` into the instructions for your Project in Claude and upload the approved files from `conhecimento/`. Use the inventory and rubric for your local review.
7. 🧠 **You** — Run `cat saidas/primeiro/05-testes.md` and `cat saidas/primeiro/06-regua.md`. Run the cases in a test project and record what you observe. Use the archived copy and draft only in the conflict exercise, outside your working project.
8. 🧠 **You** — If the beta appears in your account, read [the guide to Claude Projects](PROJETOS-CLAUDE.en.md), review the output of `cat saidas/primeiro/07-pedido-coordenador.md`, and use it as a manual exercise.

## Reproducible run

```sh
python3 projeto.py gerar --modelo pequeno-comercio --sem-entrevista \
  --profissao 'Responsável por papelaria fictícia' \
  --tarefa 'Preparar respostas internas de atendimento' \
  --tom 'Cordial, breve e claro' \
  --nunca-fazer 'Prometer entrega sem validação ou coletar dados excessivos' \
  --saida saidas/comercio
```

Use the other identifiers with `--modelo` to work with their own documents and examples. With `--sem-entrevista`, the model and all four fields are required. For each field, you can instead pass the path to a local UTF-8 file using `--profissao-arquivo`, `--tarefa-arquivo`, `--tom-arquivo`, or `--nunca-fazer-arquivo`. The file can contain multiple lines. Use only one input method per field. The examples stay as written when you customize the fields, so review them for your task.

The same models, field values, and code produce identical bytes in another folder. Choose an output folder that does not exist. The generator rejects even an existing empty folder. Input and output files must stay inside the kit directory after resolving any symbolic links. A write failure can leave a partial output folder. The generator never overwrites it, so review it and choose a new destination.

## Generated files

- `00-entrevista.json` records the choices needed to reproduce the run.
- `01-instrucoes.md` contains standing instructions and a concrete example.
- `02-conhecimento.md` contains the inventory, usage guidance, and the full initial contents.
- `03-recorte.md` defines the context, scope, and minimum inputs.
- `04-versoes.md` explains how to select the approved version and handle ambiguities.
- `05-testes.md` lists five questions with distinct expected outcomes and space to record observations.
- `06-regua.md` gives pass/fail criteria for each case and for the set as a whole.
- `07-pedido-coordenador.md` contains an optional two-thread exercise for the beta.
- `conhecimento/` contains three fictional versions for each model, one archived, one approved, and one draft.

Edit the model data in `modelos/<identificador>/modelo.json` and the adjacent Markdown files. The small business example already has an approved policy. If the channel or reason is missing, ask the team only for the missing information. Confirm only the validated date and use the minimum data needed. Keep using the approved policy when a later draft exists.

## Editorial checker and limits

```sh
python3 projeto.py conferir
printf 'Sempre use emojis\nNunca use emojis\n' | python3 projeto.py conferir -
```

Without a file, the checker accepts plain text or pasted text using `::` and `.`. With `-`, it reads stdin until EOF. It measures length in Unicode characters, including spaces and line breaks. CRLF counts as two characters. The default threshold of 6000 is an adjustable editorial setting. The checker warns only when the count exceeds that threshold, which is independent of any platform limit.

To flag contradictions, the checker looks for “Sempre” and “Nunca” clauses with the same action text up to punctuation, ignoring case, accents, and repeated spaces. It reports line numbers. Its matching rules can miss conflicts or flag false positives when synonyms, conditions, quotations, or context affect the meaning.

To recognize a concrete example, the checker requires a line in the form `Entrada: texto` followed within eight lines by `Resposta: texto` or `Saída: texto`. Both lines must contain text after the label. It checks structure only, so placeholders can pass and unlabeled examples can go unrecognized. Review the example yourself for quality and specificity.

Exit code `0` indicates successful generation or a check with no warnings. Code `1` indicates editorial warnings. Code `2` indicates a usage, read, or write error. Code `130` indicates cancellation. A check can pass even when the instructions contain errors.

## Local workflow

The workflow takes you through the interview, document review, editorial check, and testing in a Project. The playbook shows how to build the kit locally starting from an empty folder. The kit contains the generator, the checker, and editable model data. The HTML guide offers the workflow in Portuguese, English, and Spanish. **The kit’s interface is in Portuguese, and it generates files in Portuguese.**

## Based on Claude’s documentation

The [documentation on classic Projects and the beta](https://support.claude.com/en/articles/9517075-what-are-projects) and the [documentation on Projects with a coordinator](https://code.claude.com/docs/en/claude-projects) were consulted on 23/12/2026. See [how to use the kit with classic Projects or the beta](PROJETOS-CLAUDE.en.md).
Testing on this machine covered the local kit only.
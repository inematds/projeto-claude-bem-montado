# Build Projeto Claude Bem Montado

Set up the CLI and templates locally to turn an interview into instructions, documents, and repeatable tests.

```text
Interview and template → instructions and documents → checker → test in the Claude project
```

The local workflow requires Git to clone the repository and Python 3.9 or later. It was verified with Python 3.12 on Linux on 22/12/2026. The generator uses the Python standard library and runs without a service or subscription. The response evaluation is a manual step that uses a Claude account. The kit generates its files in Portuguese.

```text
projeto.py       CLI, interview, template selection, generation, and checking
modelos/         three editable templates, each with three fictional policy versions
tests/           local tests, including tests of the main CLI entry point
bancada/         prompt, instructions, observed responses, and scoring rubric
```

## 1. Set up the components

🧠 In an empty folder, clone the repository and open the kit as shown below.

```sh
git clone https://github.com/inematds/projeto-claude-bem-montado.git &&
cd projeto-claude-bem-montado &&
python3 projeto.py --ajuda
```

You should see the `gerar` and `conferir` commands. The `projeto.py` file contains both commands and the template contract. Each `modelo.json` contains the four interview fields, documents, an example, and five test cases.

To build a variation with Claude Code or Codex, open the repository root and ask:

> Read `modelos/professor/modelo.json` and the associated policy files. Propose a fictional variation that preserves the JSON contract and the distinction between the archived, approved, and draft versions. Run our standard-library tests, show the results, and explain them in English.

## 2. Generate your first kit

⚙️ Run the CLI without the interview to reproduce an example:

```sh
python3 projeto.py gerar --modelo professor --sem-entrevista \
  --profissao 'Professor de ciências' --tarefa 'Preparar revisão de aula' \
  --tom 'Didático e breve' --nunca-fazer 'Inventar notas' --saida saidas/professor
```

Check that eleven files were generated. Open `01-instrucoes.md`, `02-conhecimento.md`, and `05-testes.md` to verify the rules, the inventory, and the five test cases.

## 3. Check the instructions and test cases

⚙️ Run the checker and the tests:

```sh
python3 projeto.py conferir saidas/professor/01-instrucoes.md
python3 -m unittest discover -s tests -v
```

The checker reports no structural warnings for the sample instruction, and the tests end with `OK`. The checker detects simple patterns. Review the result yourself and verify that the prohibition and the example both apply to the task.

## 4. Use and adapt the result

🧠 In Claude, add the instruction and the approved files to a test project. Run each question in `05-testes.md` and record the evidence in `06-regua.md`. See the [evaluation results](bancada/RESULTADO.md) for an example of how to document a comparison. The comparison was run with Claude Code through the subscription.

See the [Claude usage guide](PROJETOS-CLAUDE.en.md) for setup instructions for the classic or beta interface. For the beta, the CLI also generates `07-pedido-coordenador.md`, an exercise with two deliverables and a human review. The beta interface has yet to be tested.

The kit runs only when you invoke the CLI. The generated files stay in the folder you choose. If the folder already exists, choose another one. If the checker misses an example written in prose, label the input and the response so it can find both.
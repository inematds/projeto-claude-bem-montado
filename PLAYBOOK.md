# Construir o Projeto Bem Montado

Monte a CLI e os modelos localmente para transformar uma entrevista em instruções, documentos e testes repetíveis.

```text
Entrevista e modelo → instruções e documentos → conferidor → teste no Projeto
```

Requisitos do fluxo local: Git para obter o repositório e Python 3.9 ou posterior. A verificação foi feita com Python 3.12 em Linux em 22/12/2026. O gerador usa a biblioteca padrão e roda sem serviço ou assinatura. A bancada de respostas é uma etapa manual que usa uma conta Claude.

```text
projeto.py       CLI, entrevista, seleção do modelo, geração e conferência
modelos/         três modelos editáveis, cada um com três versões fictícias de política
tests/           testes locais, inclusive da entrada principal da CLI
bancada/         pedido, instruções, respostas observadas e régua
```

## 1. Materialize os componentes

🧠 Em uma pasta vazia, obtenha o repositório e abra o kit como abaixo.

```sh
git clone https://github.com/inematds/projeto-claude-bem-montado.git &&
cd projeto-claude-bem-montado &&
python3 projeto.py --ajuda
```

Você deve ver os comandos `gerar` e `conferir`. O arquivo `projeto.py` tem os
dois comandos e o contrato do modelo. Cada `modelo.json` contém os quatro
campos da entrevista, documentos, exemplo e cinco casos de teste.

Para construir uma variação com Claude Code ou Codex, abra a raiz do repositório e peça: “Leia `modelos/professor/modelo.json` e os arquivos de política associados. Proponha uma variação fictícia mantendo o contrato JSON e a distinção entre versões arquivada, aprovada e rascunho. Rode nossos testes stdlib e mostre o resultado.”

## 2. Gere o primeiro kit

⚙️ Rode a CLI sem entrevista para reproduzir um caso:

```sh
python3 projeto.py gerar --modelo professor --sem-entrevista \
  --profissao 'Professor de ciências' --tarefa 'Preparar revisão de aula' \
  --tom 'Didático e breve' --nunca-fazer 'Inventar notas' --saida saidas/professor
```

Confira os onze arquivos gerados. Abra `01-instrucoes.md`, `02-conhecimento.md` e `05-testes.md` para verificar as regras, o inventário e os cinco casos.

## 3. Confira instruções e casos

⚙️ Faça uma conferência e execute os testes:

```sh
python3 projeto.py conferir saidas/professor/01-instrucoes.md
python3 -m unittest discover -s tests -v
```

A instrução de exemplo sai sem alertas de estrutura e os testes terminam em `OK`. O conferidor identifica padrões simples. Faça também a leitura humana do resultado e verifique se a proibição e o exemplo se aplicam à tarefa.

## 4. Use e adapte o resultado

🧠 No Claude, insira a instrução e os arquivos aprovados em um projeto de teste. Rode cada pergunta em `05-testes.md` e registre a evidência em `06-regua.md`. Consulte [a bancada medida](bancada/RESULTADO.md) para ver como documentar uma comparação. A comparação foi medida com Claude Code pela assinatura.

Consulte [o guia de uso no Claude](PROJETOS-CLAUDE.md) para configurar o clássico ou o beta. No beta, a CLI também entrega `07-pedido-coordenador.md`, um exercício com duas entregas e revisão humana. A interface do beta não foi testada.

O kit só roda quando você chama a CLI. Os arquivos gerados permanecem na pasta escolhida. Se a pasta já existe, use outra. Se o conferidor não identificar um exemplo escrito em prosa, rotule a entrada e a resposta para que ele consiga localizar os dois elementos.

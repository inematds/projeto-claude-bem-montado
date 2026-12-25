# Projeto Claude Bem Montado

[![Projeto Claude Bem Montado](guia/assets/banner.jpg)](https://inematds.github.io/projeto-claude-bem-montado/guia/)

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

## O que é

Você quer começar um pedido sem digitar o mesmo contexto toda vez. O Projeto Bem Montado é um kit para quem repete tarefas no Claude. Você responde a uma entrevista, recebe instruções editáveis e decide quais documentos o Claude vai consultar. O conferidor destaca indícios de problemas, e a régua ajuda você a julgar cada resposta. Para gerar os materiais, use um computador com Python.

[Guia de uso e roadmap](https://inematds.github.io/projeto-claude-bem-montado/guia/) · [Construir do zero](PLAYBOOK.md)

### Pedido para começar

> Leia o repositório https://github.com/inematds/projeto-claude-bem-montado. Explique em português como o kit transforma uma tarefa recorrente em instruções e arquivos. Mostre o exemplo de pequeno comércio. Antes de mudar arquivos, confirme comigo a pasta e a tarefa. Com meu OK, rode os testes locais, gere o kit e abra as instruções, o inventário, as perguntas e a régua. Ajude-me a escolher o material aprovado. Eu vou usar minha conta do Claude para testar a resposta. Se eu tiver acesso ao beta, mostre o exercício para o coordenador e como vou conferir cada resultado.

---

Python 3.9 ou superior, somente biblioteca padrão. O gerador e o conferidor rodam localmente, sem dependências além do Python. “Modelo” significa um conjunto editável de documentos fictícios.

[Construir do zero](PLAYBOOK.md) · [Bancada de 22/12/2026](bancada/RESULTADO.md)

## Quanto custa

O guia e o kit são gratuitos, e gerar e conferir os arquivos no seu computador não gasta IA. Para testar no Claude, você usa o limite da sua conta. O Projeto clássico funciona no plano gratuito. O beta depende da conta e do plano: confira o preço no site oficial.

- **🧠 IA:** O Claude responde às perguntas de teste e às suas tarefas. Cada resposta gasta o limite do seu plano. Se um assistente no terminal montar o kit, ele também gasta.
- **⚙️ Programa, sem IA:** A entrevista, a criação dos arquivos, o conferidor e os testes do programa rodam com Python no seu computador, sem gastar IA.

## O que vem no kit

Este kit serve para montar um Projeto no Claude sem repetir o contexto a cada pedido e conferir o que você preparou; entrevista, modelos e arquivos gerados são em português. Para isso, você recebe:

**As peças principais**

- **[Entrevista que gera o kit](projeto.py)**: pergunta em português profissão, tarefa, tom e limites, e cria uma pasta com instruções e documentos em português para editar.
- **[Conferidor de instruções](projeto.py)**: conta caracteres, aponta a mesma ação com “Sempre” e “Nunca” e avisa se não achar exemplo com “Entrada:” e “Resposta:”.
- **[Modelo para professor](modelos/professor/modelo.json)**: traz, em português, um caso fictício de revisão de aula, com regras, exemplo e cinco perguntas de teste com resposta esperada.
- **[Modelo para pequeno comércio](modelos/pequeno-comercio/modelo.json)**: traz, em português, uma papelaria fictícia que prepara respostas de atendimento, com regras, exemplo e cinco perguntas de teste.
- **[Modelo para criador de conteúdo](modelos/criador-conteudo/modelo.json)**: traz, em português, um canal fictício de jardinagem que rascunha posts, com regras, exemplo e cinco perguntas de teste.
- **[Documentos em três versões](modelos/pequeno-comercio/politica-v2.md)**: mostram, em português, uma regra arquivada, uma aprovada e um rascunho, para testar se o Claude usa a versão certa.
- **[Régua e pedido para o beta](projeto.py)**: saem em português com o kit gerado: uma tabela para dar nota às respostas e um exercício com duas tarefas separadas.

**O que vem junto**

- **[Orientação para clássico e beta](PROJETOS-CLAUDE.md)**: explica onde colocar instruções e documentos em cada tipo de Projeto, com base na documentação oficial.
- **[Playbook de montagem](PLAYBOOK.md)**: mostra o passo a passo, da pasta vazia ao primeiro kit gerado, conferido e pronto para testar no Claude.
- **[Comparação já feita](bancada/RESULTADO.md)**: mostra um teste entre instrução genérica e montada, com respostas completas, régua e o resultado: empate.
- **[Testes do programa](tests/test_projeto.py)**: conferem no seu computador se a entrevista, a geração dos arquivos e o conferidor funcionam, sem usar IA.

## Instalação técnica

Em uma pasta vazia, faça o download com Git e confira a entrada da CLI.

```sh
git clone https://github.com/inematds/projeto-claude-bem-montado.git
cd projeto-claude-bem-montado
python3 projeto.py --ajuda
```

A ajuda deve mostrar os comandos `gerar` e `conferir`. Se você já tem a pasta do
repositório, abra o terminal nela e inicie pelo comando de ajuda.

## O processo, do início ao fim

1. 🧠 Você: consulte `python3 projeto.py --ajuda` e escolha professor, pequeno comércio ou criador de conteúdo.
2. ⚙️ Script: execute `python3 projeto.py gerar --saida saidas/primeiro`. Digite o identificador do modelo (`professor`, `pequeno-comercio`, `criador-conteudo`) e responda profissão, tarefa recorrente, tom e nunca fazer. Enter aceita a sugestão mostrada; nenhum campo pode ficar vazio. Para colagem de várias linhas, digite `::`, cole e encerre com uma linha `.`. EOF antes do término cancela com erro.
3. 🧠 Você: revise os arquivos gerados com `cat saidas/primeiro/01-instrucoes.md` e `cat saidas/primeiro/02-conhecimento.md`. Edite os documentos fictícios e mantenha inventário, exemplo e testes coerentes com a tarefa.
4. ⚙️ Script: execute `python3 projeto.py conferir saidas/primeiro/01-instrucoes.md --limiar-editorial 6000`.
5. ⚙️ Script: verifique o kit com `python3 -m unittest discover -s tests -v`. Inclui testes unitários e subprocessos reais da CLI, sem IA.
6. 🧠 Você: cole o conteúdo de `01-instrucoes.md` nas instruções do seu Projeto no Claude e suba os arquivos aprovados de `conhecimento/`. O inventário e a régua são para sua revisão local.
7. 🧠 Você: consulte `cat saidas/primeiro/05-testes.md` e `cat saidas/primeiro/06-regua.md`. Rode os casos em um projeto de teste e anote o que observou. Use a cópia arquivada e o rascunho apenas no exercício de conflito, fora do projeto de trabalho.
8. 🧠 Você: se o beta aparecer na sua conta, leia `PROJETOS-CLAUDE.md`, revise o resultado de `cat saidas/primeiro/07-pedido-coordenador.md` e use-o como exercício manual.

## Execução reproduzível

```sh
python3 projeto.py gerar --modelo pequeno-comercio --sem-entrevista \
  --profissao 'Responsável por papelaria fictícia' \
  --tarefa 'Preparar respostas internas de atendimento' \
  --tom 'Cordial, breve e claro' \
  --nunca-fazer 'Prometer entrega sem validação ou coletar dados excessivos' \
  --saida saidas/comercio
```

Troque `--modelo` pelos outros identificadores para usar seus documentos e exemplos próprios. Todos os quatro campos e o modelo são exigidos com `--sem-entrevista`. Cada campo aceita a alternativa `--profissao-arquivo`, `--tarefa-arquivo`, `--tom-arquivo` ou `--nunca-fazer-arquivo`, com caminho UTF-8 local, inclusive multilinha. Não combine texto e arquivo para o mesmo campo. Campos personalizados não reescrevem os exemplos: revise-os.

Mesmos modelos, campos e código produzem os mesmos bytes em outra pasta. A saída deve ser nova: até uma pasta vazia existente é recusada. Arquivos de entrada e saída devem ficar dentro do kit, inclusive após resolver links simbólicos. Uma falha de gravação pode deixar pasta parcial, que nunca é sobrescrita; revise-a e escolha outra saída.

## Arquivos produzidos

- `00-entrevista.json`: escolhas reproduzíveis.
- `01-instrucoes.md`: instruções permanentes e exemplo concreto.
- `02-conhecimento.md`: inventário, uso e conteúdo integral inicial.
- `03-recorte.md`: contexto, escopo e entradas mínimas.
- `04-versoes.md`: seleção da versão aprovada e tratamento de ambiguidades.
- `05-testes.md`: cinco perguntas com expectativas distintas e observações pendentes.
- `06-regua.md`: critérios binários por caso e aprovação do conjunto.
- `07-pedido-coordenador.md`: exercício opcional de duas threads para o beta.
- `conhecimento/`: três versões fictícias por modelo, arquivada, aprovada e rascunho.

Edite os bancos em `modelos/<identificador>/modelo.json` e nos Markdown adjacentes. No pequeno comércio a política já é aprovada: se faltar canal ou motivo, peça à equipe apenas o dado que falta. Só confirme a data validada e use os dados mínimos. O rascunho posterior não substitui a política aprovada.

## Conferidor editorial e limites

```sh
python3 projeto.py conferir
printf 'Sempre use emojis\nNunca use emojis\n' | python3 projeto.py conferir -
```

Sem arquivo, aceita texto simples ou colagem com `::` e `.`. Com `-`, lê stdin até EOF. Conta caracteres Unicode, incluindo espaços e quebras (CRLF conta dois caracteres), não bytes ou tokens. O limiar padrão de 6000 é uma escolha editorial ajustável, **não um limite da plataforma**. Só alerta quando a contagem excede o limiar.

Contradições: procura cláusulas “Sempre” e “Nunca” com a mesma ação textual até pontuação, ignorando caixa, acentos e espaços repetidos. Informa números de linha. Não entende sinônimos, condições, citações ou contexto: pode deixar passar conflitos e produzir falsos positivos.

Exemplo concreto: exige uma linha `Entrada: texto` seguida de `Resposta: texto` ou `Saída: texto`, ambas não vazias, em até oito linhas. É uma heurística de estrutura, não valida a qualidade ou concretude semântica; placeholders podem passar. Exemplos sem rótulos podem não ser reconhecidos.

Códigos de saída: 0 = geração concluída ou conferência sem alertas; 1 = alertas editoriais; 2 = erro de uso/leitura/gravação; 130 = cancelamento. Sem alertas não significa instruções corretas.

## Trilha local

A trilha percorre entrevista, revisão dos documentos, conferência e teste em um Projeto. O playbook mostra a montagem local a partir de uma pasta vazia. O kit contém o gerador, o conferidor e os bancos editáveis. O guia HTML oferece a trilha em português, inglês e espanhol. A interface do kit e os arquivos gerados estão em português.

## Baseado na documentação do Claude

[Projetos clássicos e beta](https://support.claude.com/en/articles/9517075-what-are-projects) e
[Projetos com coordenador](https://code.claude.com/docs/en/claude-projects),
consultados em 23/12/2026. Veja [como aplicar no clássico ou no beta](PROJETOS-CLAUDE.md).
A interface de Projetos não foi testada nesta máquina.

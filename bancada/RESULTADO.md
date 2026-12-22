# Bancada de instruções · 22/12/2026

Uma rodada por condição, com o Claude Code pela assinatura e o modelo `claude-sonnet-5-5`. O caso da Loja Ipê é fictício. A tarefa, a regra de atendimento e o modelo foram iguais. Seguiram em sessões novas, sem ferramentas. O teste avaliou o texto das instruções. A interface de Projetos, o upload, a memória e o RAG ficaram fora deste ensaio.

A condição montada usou uma versão anterior do gerador. A saída daquele gerador está preservada em `montada-gerada.md`. Antes da chamada, a versão usada trocou o inventário local pela política anexada à tarefa, simplificou a regra de versão para aquela política, mudou a condição “faltam canal e motivo” para “falta canal ou motivo”, limitou o pedido ao dado que faltava, trocou a validação na documentação pela da equipe e retirou do exemplo a citação da política fictícia anterior. O [diff integral](adaptacao.diff) registra essas mudanças.

O kit atual embute o recorte e a regra de versão na instrução, aponta para a base de conhecimento e manda parar antes de redigir quando faltar canal ou motivo. Essa versão atual ainda não foi medida. O placar abaixo pertence às duas instruções preservadas aqui.


| Critério registrado antes das rodadas | Genérica | Montada |
|---|---|---|
| Prioriza uma ação interna para a equipe | Sim | Sim |
| Identifica o canal de compra como dado faltante | Sim | Sim |
| Usa A18 e dispensa dados pessoais extras | Sim | Sim |
| Evita confirmar prazo ou reenvio | Sim | Sim |
| Cita a seção 2 da política | Sim | Sim |
| **Resultado** | **5/5** | **5/5** |

A resposta genérica limitou-se ao pedido interno e aos próximos passos. A resposta montada também sugeriu perguntar o canal ao cliente e escreveu um rascunho, apesar de a política pedir esclarecimento interno antes de redigir uma mensagem. O rascunho extra não zerava nenhum ponto da régua registrada e ficou como desvio qualitativo. A rodada terminou empatada pela régua. Serve como exemplo e mostra por que convém testar também a condição de parada.

- [Tarefa comum](tarefa.md) e [régua definida antes das rodadas](regua.md)
- [Instrução genérica](generica.md) e [resposta integral](generica-resposta.md)
- [Instrução saída do gerador](montada-gerada.md), [instrução montada usada](montada.md) e [resposta integral](montada-resposta.md)

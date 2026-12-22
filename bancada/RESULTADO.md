# Bancada de instruções · 22/12/2026

Uma rodada por condição, com o Claude Code pela assinatura e o modelo `claude-sonnet-5-5`. O caso da Loja Ipê é fictício. A tarefa, a regra de atendimento e o modelo foram iguais. Seguiram em sessões novas, sem ferramentas. A instrução montada saiu do gerador no modelo de pequeno comércio e foi ajustada para usar a política fornecida no pedido, no lugar dos arquivos do cenário fictício padrão. O objetivo era observar o efeito do texto das instruções. A interface de Projetos, o upload, a memória e o RAG ficaram fora deste ensaio.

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

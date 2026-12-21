# Prompt: padronização do Plano de Avaliação do Tecnova (v2 homologado)

## Arquivos para anexar à conversa

Anexe todos antes de colar o prompt. O caminho é o do repositório Indicadores-de-CTI.

| # | Arquivo | Onde está | Para que serve |
|---|---|---|---|
| 1 | Plano de Avaliação Tecnova v2. [homologado].docx | (enviado à parte) | documento a padronizar |
| 2 | Canvas da Estratégia Tecnova [homologado] v.03 [revisão Claude] [FE atualizados].docx | novosFE/Squad 3/Tecnova/ | resultados esperados (RE) e prazos a que as perguntas se ligam |
| 3 | catalogo-de-codigos.pdf | modelagem-programas-llm/context/ | regras do plano (seção 3) e códigos de FI e MA |
| 4 | Tabela de Fatores Externos (final).docx | novosFE/ | substitui o Quadro 4 do catálogo; só para conferência |
| 5 | Análise de Padronização Tecnova [Claude].pdf | modelagem-programas-llm/context/ | problemas encontrados na v1 do plano |
| 6 | Revisão de padronização AMD e Tecnova [Claude].pdf | modelagem-programas-llm/context/ | o que foi aplicado na v1, o que ficou pendente e o formato do relatório |
| 7 | Plano de Avaliação Tecnova v1. [cocriado][revisão Claude].docx | modelagem-programas-llm/context/ | versão anterior já revisada, para comparar com a v2 |
| 8 | Plano de Avaliação do BFP v.3 [padronizado][revisão Claude].docx e Plano de Avaliação BPP v3. [padronizado][revisão Claude].docx | modelagem-programas-llm/context/ | exemplos de planos já padronizados |
| 9 | metricas-existentes-na-ontologia.md | novosFE/Squad 3/Tecnova/prompt-plano/ | nomes de métricas já usados por outros programas |

---

## Prompt (copie daqui para baixo)

Você vai padronizar um Plano de Avaliação de um programa de CT&I da SECTI-PE/FACEPE. Trabalhe em português.

### Contexto

A equipe do projeto Indicadores de CT&I está padronizando os documentos de todos os programas: o **Canvas da Estratégia** (o que o programa faz e quais resultados espera) e o **Plano de Avaliação** (as perguntas que avaliam esses resultados, com métricas, fontes, escopo, método, custo, risco e limitações). Depois de padronizados, os documentos viram uma ontologia em OML, consultada por SPARQL. Por isso os códigos precisam ser exatos e consistentes entre programas.

O programa é o **Tecnova**, número **PR28**. Ele concede **subvenção econômica (recurso não reembolsável) a empresas** para projetos de inovação, em parceria com a Finep. Não é programa de bolsas: o público são empresas, e a unidade de análise é o projeto ou a empresa, não o bolsista.

A versão 1 do plano já foi analisada e revisada (anexos 5, 6 e 7). O squad entregou agora a **versão 2 homologada** (anexo 1). Sua tarefa é padronizar essa versão 2.

### Arquivos anexos

1. **Plano de Avaliação Tecnova v2 [homologado]**: o documento a padronizar.
2. **Canvas do Tecnova, padronizado e com os FE atualizados**: fonte dos códigos dos resultados esperados (RE.CPn, RE.MPn, RE.LPn) e das janelas de prazo.
3. **Catálogo de Códigos (versão final de 07/07/2026)**: a seção 3 tem as regras do plano, e os Quadros 7 e 9 trazem os códigos de Fonte de Informação (FI) e de Método de Avaliação (MA).
4. **Tabela de Fatores Externos (final, 27/11/2026)**: substitui o Quadro 4 do catálogo. O plano normalmente não cita fatores externos; use a tabela só se encontrar referência a eles.
5. **Análise de Padronização do Tecnova** (v1).
6. **Revisão de padronização AMD e Tecnova**: o que foi aplicado na v1, o que ficou para decisão e o modelo de relatório.
7. **Plano do Tecnova v1 revisado**: compare com a v2.
8. **Planos do BFP e do BPP padronizados**: exemplos de como as regras foram aplicadas em outros programas.
9. **Inventário das métricas que já existem na ontologia**.

### Regras de padronização

Aplique as regras do catálogo (seção 3) e as convenções já usadas nos outros programas:

1. **Estrutura.** Quadro de quatro colunas: PERGUNTA DE AVALIAÇÃO (PA) [Resultado Associado]; MÉTRICA (ME) E FONTE DE INFORMAÇÃO (FI); ESCOPO (ES) E MÉTODO DE AVALIAÇÃO (MA); CUSTO DE EXECUÇÃO (CE), RISCO (RI) E LIMITAÇÃO (LI).
2. **Pergunta.** "PA1.", "PA2."… em sequência. Na mesma célula, o resultado associado entre colchetes, no formato `[PR28.RE.CP1]`. Se houver mais de um resultado, separe com ponto e vírgula: `[PR28.RE.CP1; PR28.RE.MP2]`.
   - Confira que **todo código de resultado existe no canvas** (anexo 2) com o mesmo prazo.
   - Na v1, a PA2 citava `PR12`, que é o número do PIBIC. Verifique se o erro continua.
3. **Métrica.**
   - Formato: código `PAn.MEm.`, título em itálico, dois-pontos e a descrição.
   - O título não leva abreviação. Nos outros planos ele é escrito com espaços ("Quantidade Total Projetos Fomentados"), e o `_` fica só nos nomes de variáveis das fórmulas.
   - A descrição diz o que é contado e as desagregações.
4. **Métrica composta (taxa, média, índice).**
   - Fórmula algébrica, seguida do bloco "Onde:" com cada variável e cada índice de desagregação.
   - Taxa percentual leva "× 100".
   - Os nomes das variáveis não têm acento nem espaço.
   - Os índices de desagregação do numerador e do denominador precisam ser os mesmos.
   - Os nomes das variáveis da fórmula precisam corresponder às métricas simples declaradas na mesma pergunta.
5. **Fonte.** Na mesma célula da métrica, prefixada pela métrica: `PA1.ME1.FI2.1 Sistema AgilFAP (FACEPE)`, com o código e a **descrição abreviada exata** do Quadro 7. Levantamento primário é `FI1.1 Levantamento primário (formulários, questionários, entrevistas, surveys)`. Confira que o prefixo da fonte é o da própria métrica: na v1 havia rótulos trocados, como uma fonte "PA1.ME2.FI…" dentro da PA1.ME1.
6. **Escopo e método.** Escopo como `PAn.ES.`, em texto simples e objetivo. Método como `PAn.MA1. Análise Descritiva: Método Longitudinal`, com o código e o nome exatos do Quadro 9.
7. **Custo.** `PAn.CE.Baixo` quando os dados vêm de uma única fonte secundária. `PAn.CE.Médio` quando vêm de duas fontes secundárias. `PAn.CE.Alto` quando vêm de mais de duas fontes secundárias ou de pelo menos um levantamento primário. **Recalcule a classe a partir das fontes da pergunta**; não copie a do documento.
8. **Risco.** `PAn.RI.Baixo`, `PAn.RI.Médio` ou `PAn.RI.Alto`, conforme o Quadro 11. Levantamento primário costuma indicar risco Alto. Se a classe do documento parecer incoerente com as fontes, comente; não troque sem justificar.
9. **Limitação.** `PAn.LI1.`, `PAn.LI2.`… Observações que descrevem limitação dos dados viram LI. Exemplo da v1: "Empresas que não receberam subvenção prévia da FACEPE não estão no AgilFAP".
10. **Métrica repetida.** Se a mesma medida aparece em mais de uma pergunta, declare-a uma vez e faça as outras perguntas citarem o código dela. Na v1, "Quantidade Total Projetos Fomentados" aparecia como PA2.ME1, PA3.ME1 e PA4.ME1. Não renumere as outras métricas: deixe a lacuna e explique em comentário.
11. **Reuso de nomes.** Antes de manter um nome de métrica, procure no anexo 9 uma métrica de **mesmo sentido** em outro programa. Se existir, proponha o nome e a definição dela, adaptando só a sigla do programa. Já identificados na v1:
    - "Participação Projetos no Interior" (PPSUS), para a participação dos projetos por região;
    - "Taxa Crescim. Emprego" e "Taxa Crescim. Faturamento" (Desafios.gov), para o crescimento das empresas;
    - "Quantidade Total Projetos Aprovados" (Pernambucanas Inovadoras), próxima de projetos fomentados.

    Não crie métrica nova quando já houver uma equivalente.
12. **Vocabulário do programa.** O Tecnova não tem "bolsa" nem "bolsista": use "subvenção", "empresa beneficiária" e "projeto". Pergunta e métrica precisam falar da mesma unidade (empresa ou projeto). Se divergirem, comente.
13. **Marcação por cores.** Nos documentos do squad, a cor da fonte indica edição em andamento: **vermelho = remover**, **verde = incluir**. Aplique essa leitura como marca de revisão: o vermelho vira exclusão rastreada e o verde fica, em preto. Registre a leitura num comentário. Exceção: os colchetes de resultado ("[PR28.RE.CP1]", "[Resultado Associado]") são vermelhos por convenção e ficam. Casos ambíguos (por exemplo, uma única letra em vermelho) ficam como estão e são comentados.
14. **Anotações de tarefa.** Frases como "Fazer medida relativa" ou "Colocar métrica para…" não são texto do plano. Retire-as do texto e transforme cada uma em comentário.
15. **Forma.** Corrija erros de digitação, espaços duplicados, concordância, linhas e células vazias e a pontuação, seguindo o padrão dos planos do BFP e do BPP.

### O que não fazer

- **Não invente conteúdo.** Se faltar escopo, método, métrica, fórmula, fonte ou limitação, não preencha por conta própria: deixe um comentário dizendo o que falta e, se ajudar, uma sugestão explícita marcada como sugestão.
- **Não decida o que é da equipe ou das autoras** (lista abaixo). Aplique só o que é padronização de forma e código; o que muda o sentido vai como comentário.
- **Não altere o documento original.** Trabalhe numa cópia.

### Pendências da v1 para conferir na v2

Para cada item, diga se a v2 resolveu, resolveu em parte ou não resolveu:

1. **PA1:** faltavam escopo, método, custo e risco. A PA1.ME1 (média de maturidade) não tinha fórmula. Para medir avanço de maturidade é preciso o TRL no início e no fim do projeto. A PA1.ME3 ("Taxa empresas TRL5") estava sem descrição, fórmula e fonte.
2. **PA2:** citava `[PR12.RE.CP2]` em vez de `[PR28.RE.CP2]`. A PA2.ME3 divide os projetos por edital e RDE pelo total do edital, o que mede a participação de cada região.
3. **PA3:** havia duas versões de métricas, MVP e TRL6, com os mesmos códigos. A pergunta e o RE.MP1 falam em MVP; as métricas de TRL6 não tinham fórmula nem fonte.
4. **PA4:** a PA4.ME5 não tinha "× 100". As métricas contam projetos, mas a pergunta fala em empresas.
5. **PA5:** faltava a medida relativa pedida na anotação (por exemplo, propriedade intelectual por projeto).
6. **PA6:** as métricas de crescimento não tinham fórmula (crescimento em relação a quê?). Faltavam métricas de faturamento, portfólio e captação de recursos. O escopo falava em "fim da bolsa".
7. **PA7:** a PA7.ME1 (respondentes do questionário) tinha só o AgilFAP como fonte, mas os respondentes vêm do levantamento primário. A taxa estava codificada como "PA4.ME3", e os nomes da fórmula não batiam com os das métricas simples.
8. **Geral:** a fonte "RAIS" estava sem código (é `FI2.2 Plataforma RAIS/CAGED (MTE)`). Nenhuma pergunta tinha limitação (LI). As janelas de curto e médio prazo se contradiziam: o médio prazo ficava "durante a vigência" de um projeto de 12 meses.

### Decisões em aberto: só comentar, não resolver

- **Equipe:** o número PR28 e o nome por extenso do programa; o formato dos títulos de métrica (com espaços ou com "_"); o reuso de nomes de métricas da ontologia; o código novo no catálogo para o orçamento federal FNDCT/Finep.
- **Autoras:** MVP × TRL6 na PA3; empresa × projeto; as métricas pendentes das anotações; as janelas de prazo; as limitações.

### Entregas

1. **Cópia revisada do plano**, chamada `Plano de Avaliação Tecnova v2. [homologado][revisão Claude].docx`, com:
   - todas as alterações como **marcas de revisão do Word** (alterações controladas), para que as autoras aceitem ou rejeitem ponto a ponto; rejeitar tudo deve devolver o original;
   - **comentários do Word** nas pendências e nas decisões, ancorados no trecho a que se referem.

   Se você não conseguir gerar marcas de revisão, avise antes de começar e proponha uma alternativa (por exemplo, texto removido riscado em vermelho e inserido em verde). Não entregue um documento já "limpo".

2. **Relatório de revisão**, no formato do anexo 6, em listas numeradas com a abertura em negrito e prosa (sem caixas de destaque):
   - **1. O que foi feito:** tabela com o documento, o arquivo gerado, a situação e o número de parágrafos alterados.
   - **2. O que precisa ser validado:**
     - 2.1 Decisões da equipe;
     - 2.2 "Aplicado, mas muda o conteúdo", para alterações feitas que mexem no sentido (como a leitura das cores);
     - 2.3 "Não aplicado: decidir", para o que ficou só como comentário.

     Inclua, para cada pendência da v1, se a v2 a resolveu.
   - **3. O que foi mudado:** cada parágrafo alterado, com o texto removido riscado e o inserido destacado.

3. **Resumo curto na conversa**: quantas alterações, quantos comentários e as três ou quatro decisões mais importantes.

Antes de editar, leia todos os anexos e confirme em poucas linhas:

- quantas perguntas e métricas a v2 tem;
- quais resultados do canvas ela cobre e quais ficam sem pergunta;
- o que mudou em relação à v1.

Depois disso, faça a revisão.

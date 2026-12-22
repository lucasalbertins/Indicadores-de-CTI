# Método: dos documentos dos squads aos `.oml`

Este documento descreve como os **canvas da estratégia** e os **planos de avaliação** padronizados de cada squad viram os `.oml` de description dos programas, e como o que não dá para modelar volta para o time como pendência.

O trabalho acontece na branch `padronizacao-squads`, que sai da `main` e volta para ela **uma única vez**, quando todos os programas estiverem prontos (ver [Merge final](#10-merge-final)). A referência de estilo dos `.oml` continua sendo o PBPG (`programas/programasFormacaoFixacaoTalentos/PBPG/`).

## 1. O caminho completo

```
análise de padronização → documento padronizado → extração → spec → gerador → owlReason → painel
```

1. **Análise de padronização.** Diagnóstico de cada canvas e plano contra o catálogo de códigos, feito antes da padronização. Fica em [`referencias/analises-padronizacao/`](referencias/analises-padronizacao/), por squad, com o quadro consolidado das pendências recorrentes.
2. **Documento padronizado.** O squad corrige o canvas e o plano e devolve os `.docx`. Eles vão para `documentos/squadN/<programa>/`, fora do git (seção 3).
3. **Extração.** [`ferramentas/extrair.py`](ferramentas/extrair.py) transforma cada `.docx` em texto: versão com as alterações controladas aceitas, versão marcada e comentários.
4. **Spec.** Quem modela escreve à mão `squadN/_specs/<SIGLA>.json`: cada item do documento, a instância da ontologia que o representa e as pendências. O rascunho do plano sai de [`ferramentas/plano2spec.py`](ferramentas/plano2spec.py).
5. **Gerador.** [`ferramentas/gerar_oml.py`](ferramentas/gerar_oml.py) confere cada código contra a ontologia, escreve `<SIGLA>.oml` e `PA_<SIGLA>.oml` e reconstrói `painel/pendencias.json`.
6. **owlReason.** Valida a ontologia inteira. O esperado é `BUILD SUCCESSFUL` com 0 falhas (seção 11).
7. **Painel.** Mostra, por squad e por programa, o que entrou no `.oml` e as pendências abertas. O link da aba de cada programa é o que se envia ao representante do squad.

## 2. Estrutura da pasta

```
modelagem-programas-llm/
├── README.md, METODO.md
├── ferramentas/           extrair.py, plano2spec.py, gerar_oml.py, relatorio_mudancas.py
├── geral.json             squads, ordem dos programas e pendências gerais (G*)
├── painel/                index.html (fixo) e pendencias.json (gerado; não editar à mão)
├── referencias/           catálogo de códigos, tabela final de FE, inventário de métricas, análises de padronização
├── squad1/, squad3/, ...  CONTEXTO.md do squad, _specs/<SIGLA>.json, <SIGLA>/mudancas/
├── documentos/            .docx dos programas, em squadN/<programa>/ (fora do git)
└── experimento-2026-08/   experimento de agosto de 2026 (histórico; não é o método atual)
```

Cada squad tem um `CONTEXTO.md` com os programas, a situação de cada um, a versão dos documentos usada e o registro do que foi feito. Leia o do squad antes de mexer num programa dele.

Para incluir um squad novo: criar `squadN/` e `squadN/_specs/`, acrescentar o squad em `geral.json` (`id`, `nome`, `pasta`, `ordem`, `programas`, `nota`) e rodar o gerador com `--painel`.

## 3. Documentos dos programas (fora do repositório)

- Os `.docx` **não entram no repositório**. O repositório é público e os documentos trazem comentários de revisão, nomes de quem revisou e texto em edição.
- Cada pessoa coloca os documentos que recebe em `modelagem-programas-llm/documentos/squadN/<programa>/`, com os nomes de pasta e de arquivo como vieram. No Squad 1 as pastas seguem o padrão `PRnn. Nome`; no Squad 3, a sigla.
- A pasta está no `.gitignore` da branch. Na `main`, que não tem essa linha, acrescente `modelagem-programas-llm/documentos/` ao `.git/info/exclude` do seu clone.
- Arquivo ignorado não vai para o GitHub. Quem mantém a modelagem guarda uma cópia dos documentos fora do repositório.
- **Versões:** documento corrigido pelo squad volta com a versão no nome (ex.: `v3`). Documento corrigido por nós ganha o motivo entre colchetes (ex.: `[FE atualizados]`). Nunca apague a versão anterior.
- Só valem os documentos dessa pasta. As versões antigas de canvas em `experimento-2026-08/context/` não são fonte de nenhum programa.

## 4. Passo a passo de um programa

Todos os comandos rodam na raiz do repositório, com Python 3.

### 4.1 Extrair

```
python -I modelagem-programas-llm/ferramentas/extrair.py "<arquivo.docx>" <pasta_temporaria>/<prefixo>
```

O arquivo pode ser dado pelo caminho completo ou relativo a `documentos/` (ex.: `"squad3/AMD/Canvas ... .docx"`). Saem três arquivos:

- `<prefixo>.aceito.txt`: o texto com as alterações controladas aceitas (é o que se modela);
- `<prefixo>.marcado.txt`: inserções `[+...+]`, exclusões `[-...-]` e fonte colorida `{cor:texto}`;
- `<prefixo>.comentarios.txt`: os comentários, com o trecho a que se referem.

Grave a saída **fora do repositório**: o arquivo de comentários traz o nome de quem comentou.

Nos documentos, cor de fonte indica edição em andamento: vermelho = remover, verde = incluir. Os colchetes vermelhos dos resultados ficam.

### 4.2 Escrever a spec

`squadN/_specs/<SIGLA>.json`, escrita à mão a partir do texto aceito. Campos principais:

| Campo | Conteúdo |
|---|---|
| `pr`, `nome`, `nome_programa`, `categoria`, `pasta` | número do programa (`PRnn`), nome curto, nome completo, categoria em `programas/`, pasta (quando difere da sigla) |
| `fonte_canvas`, `fonte_plano`, `canvas_versao` | documentos usados (pasta e arquivo, relativo a `documentos/`) e versão do canvas |
| `descricao`, `og`, `oe`, `re`, `janelas` | descrição do programa, objetivo geral, objetivos específicos (`{"OB.ES1": "..."}`), resultados (`code`, `prazo`, `ob`, `nome`) e as janelas de prazo |
| `parceiros`, `fe`, `entradas`, `atividades`, `saidas`, `publicos` | itens do canvas: `code` (instância da ontologia), `local` (código do documento), `doc` (texto do documento) e, se for o caso, `pend`, `texto` (comentário que vai no `.oml`) e `excluir: true` (fica fora). Em `publicos`, `tipo`: `direto` ou `indireto` |
| `plano` | `versao`; `pas` (perguntas, com `re`, `metricas`, `es`, `ma`, `custo`, `risco`, `li`, `pend`); `pas_fora`; `metricas` (`code`, `nome`, `descricao`, `fontes`, `formula`, `pend`); `metricas_fora` |
| `pendencias` | as pendências do programa (seção 6) |
| `painel` | `situacao`, `canvas`, `plano`, `nota` e, opcional, `rotulo` (nome de exibição, como `Solano Trindade` para `SolanoTrindade`) |

Na métrica, `pend` pode ser um id (vira `// RESSALVA`) ou uma lista `[{"id", "texto", "excluir"}]`. Com `excluir: true`, vira `// PENDENTE`, para quando uma fonte da métrica ficou fora.

O rascunho do plano sai do `plano2spec.py`, que lê a tabela do plano padronizado e separa PA, métricas, fontes, fórmula, ES, MA, CE, RI e LI:

```
python -I modelagem-programas-llm/ferramentas/plano2spec.py <prefixo>.aceito.txt > rascunho.json
```

Revise o rascunho à mão antes de levá-lo para a spec. Acrescente a sigla na `ordem` do squad em `geral.json`.

### 4.3 Gerar

```
python -I modelagem-programas-llm/ferramentas/gerar_oml.py <SIGLA> [<SIGLA> ...]
python -I modelagem-programas-llm/ferramentas/gerar_oml.py --painel      # só reconstrói o painel
```

O gerador:

- acha a spec na pasta do squad e para se a mesma sigla tiver spec em dois squads;
- confere cada código contra `description/` e para se algum não existir, se um FE não for do catálogo novo, se uma métrica não tiver fonte ou se um RE citado não existir;
- escreve os `.oml` em `programas/<categoria>/<pasta>/` com LF. Se o arquivo já existe com CRLF (como o BFP e o BPP no repositório), mantém o CRLF;
- avisa se falta o `includes` no `description/bundle.oml` e se dois programas usam o mesmo PR;
- imprime documento × instância, para conferência;
- reconstrói `painel/pendencias.json`, e para se um id de pendência se repetir.

### 4.4 Registrar no bundle e validar

Acrescente as linhas `includes` dos dois arquivos em `src/oml/secti.pe.gov.br/indicador_cti/description/bundle.oml` e rode o `owlReason` (seção 11).

### 4.5 Saída esperada

1. `<SIGLA>.oml`: canvas (`C-PRn`, versão), `programaCTI`, parceiros, FE (`fatoresExternos:FE.*`), entradas, atividades, saídas, `direcionadoA` com `base:tipo`, `OB.GE`, `OB.ESn` e `RE.{CP,MP,LP}n` com `canvas:prazo`, além do `buscaAtingir` conforme os colchetes do canvas.
2. `PA_<SIGLA>.oml`: plano (`PAV1`), perguntas `PAn` com `alinhaComResultado`, escopos, métodos, limitações e métricas (cada uma com pelo menos uma `temFonte`).
3. Fórmulas: registradas como comentário `// Fórmula:` no `PA_<SIGLA>.oml`, exatamente como no documento. O detalhamento OpenMath (`metricas<SIGLA>/`) não é gerado nesta etapa.

## 5. Como os códigos são resolvidos

Referências válidas:

- [`referencias/catalogo-de-codigos.pdf`](referencias/catalogo-de-codigos.pdf): catálogo de 07/07/2026. O Quadro 4 (fatores externos) foi substituído pela tabela final;
- [`referencias/tabela-final-fatores-externos.pdf`](referencias/tabela-final-fatores-externos.pdf): tabela final de fatores externos, de 27/11/2026;
- [`referencias/metricas-existentes-na-ontologia.md`](referencias/metricas-existentes-na-ontologia.md): inventário das métricas que já existem na ontologia.

Regras:

- **PC, EN, PU, FI, MA:** código do catálogo, **conferindo o texto** com a instância do repositório. Nos prefixos `PU.DI` e `PU.IN`, tire o `DI`/`IN` para achar a instância; direto ou indireto vai no `base:tipo` do `direcionadoA`.
- **FE:** códigos da tabela final (`FE.OPn`, `FE.AMn`), ligados ao catálogo novo `fatoresExternos/fatoresExternos.oml` (51 fatores). FE com código local, ou da numeração anterior à tabela final, é ligado pelo sentido como **ressalva**. Item que não é fator externo (efeito do próprio programa) fica fora como **impede**. Item de FE sem código ou fora da tabela é pendência.
- **AC, SA:** a numeração é local de cada canvas. **Mapeie pelo sentido** para `atividadesChave.oml` (AC1–AC39) e `saidas.oml` (SA1–SA49). Sem equivalente, é pendência: criar instância exige editar arquivo compartilhado, o que depende de autorização.
- **OB, RE:** locais do programa, declarados no próprio `.oml`.
- **Métricas:** reaproveite nome e descrição de métrica equivalente que já exista. Não declare a mesma métrica duas vezes no mesmo plano.

Pendências gerais entre o catálogo e a ontologia, que afetam qualquer programa que use esses códigos (detalhes em `geral.json`):

- **G1** PC1.10–PC1.18, **G2** PC2.10, **G3** PC3.1 e **G4** PU1.17 e PU1.18: resolvidas em 21/12/2026. A ontologia passou a seguir o catálogo, e os programas que usavam o sentido antigo foram apontados para o código de mesmo sentido;
- **G5** EN2.3–EN2.7 e EN5.7 e **G6** FI3.8: resolvidas em 22/12/2026. EN2.3 a EN2.6 ganharam os textos do catálogo, o EN2.7 e o FI3.8 foram criados e o EN5.7, que o catálogo deixa sem texto, saiu da ontologia (o sentido dele passou ao EN2.5).

A ontologia também tem o EN1.7 Orçamento federal - FNDCT/Finep, criado em 21/12/2026 para o Tecnova, que ainda precisa entrar no catálogo.

Ao modelar um programa que use um desses códigos, acrescente a sigla dele em `programas` da pendência, em `geral.json`.

## 6. Pendências

Tudo o que não dá para modelar porque o documento está fora do padrão, incompleto ou errado vira uma pendência para o time corrigir.

| Gravidade | O que acontece | Exemplos |
|---|---|---|
| **impede** | o item fica **fora** do `.oml` até ser corrigido | código que não existe no catálogo ou na ontologia; código cujo texto diverge da instância; item sem código; RE citado numa pergunta que não existe no canvas; métrica sem fonte; número de programa em conflito; FE fora da tabela |
| **ressalva** | o item **entra** no `.oml`, com a suposição registrada | AC ou SA mapeada por aproximação; FE com código local ligado pelo sentido; fórmula com índice inconsistente modelada pela leitura mais provável; erro de digitação corrigido |

- No `.oml`, um comentário `// PENDENTE (Pnn): ...` fica no lugar do item que ficou fora, e um `// RESSALVA (Pnn): ...` junto do item que entrou com suposição.
- Campos de cada pendência: `id`, `programas`, `doc` (canvas, plano, catálogo, ontologia), `onde`, `problema`, `acao`, `quem` (`Squad` ou `Modelagem`, ver abaixo), `gravidade` e `situacao` (`aberta` ou `resolvida`).
- **Numeração:** `G*` para as gerais (catálogo × ontologia, em `geral.json`). `P*` sequencial e **único entre todos os squads**, porque o painel é um só e os ids aparecem nos comentários dos `.oml`. A próxima P é a seguinte à maior que já existe no painel.
- Pendência resolvida não sai da lista: muda para `resolvida`. Quando o squad decide manter algo como está, a decisão é registrada no texto da pendência antes de marcá-la como resolvida.
- Situação do programa no painel: `aguardando` (sem documentos), `modelando`, `pendente` (`.oml` criado, com pendências) e `criado` (nenhuma pendência que impede).
- **Não edite `painel/pendencias.json` à mão:** ele é gerado de `geral.json` e das specs.

### Quem corrige

Cada pendência tem um responsável. Ao representante do squad só vão as que ele pode resolver.

- **`Squad`:** o problema está no documento. Exemplos:
  - código fora do catálogo ou da tabela final de fatores externos, ou código local;
  - item que não pertence à seção, como um efeito do programa listado como fator externo;
  - texto que não bate com o código;
  - campo, métrica ou fórmula faltando, ou incoerente;
  - alteração controlada ou comentário em aberto.

  Se o catálogo já tem um item equivalente, o squad troca o código no documento. Um fator externo que não está na tabela final é sempre do squad: a tabela é fechada.
- **`Modelagem`:** o documento segue o padrão, e o problema está na ontologia, no catálogo ou no nosso mapeamento. Exemplos:
  - item do catálogo ou da tabela final que falta na ontologia ou diverge dela (as `G*`);
  - atividade ou saída sem instância equivalente: o catálogo não padroniza AC e SA, então o texto livre do canvas é legítimo;
  - aproximação a confirmar;
  - padrão de nomes de métrica;
  - número do programa.

  O catálogo de códigos é mantido pela nossa equipe. Um item legítimo que falta nele (parceiro, entrada, público ou fonte) é incluído por nós, no catálogo e na ontologia. Depois, o squad só põe o código novo no documento.

Pendências de `Modelagem` que mexem em arquivo compartilhado da ontologia dependem de autorização e entram em commit separado (seção 9). Enquanto alguma delas impedir, o programa não passa a `criado`.

### Painel

- Separado por squad. Cada squad tem uma visão geral (números, quadro dos programas e pendências, com filtros), uma aba por programa (situação, nota, arquivos, "o que entrou no `.oml`" por seção e pendências do programa) e a aba **Catálogo × ontologia**.
- As pendências aparecem em dois blocos: **Para o squad resolver** (`Squad`), primeiro, e **Com a equipe de modelagem** (`Modelagem`), só para informação.
- As pendências de um squad são as dos programas dele mais as `G*`.
- Links por hash: `#squad3`, `#squad3/AMD`, `#squad1/SolanoTrindade`, `#squad1/Geral`.
- A versão publicada é atualizada por quem mantém a modelagem, a partir de `painel/index.html` e `painel/pendencias.json`. Para ver localmente: `python -m http.server 8000 -d modelagem-programas-llm/painel` e abrir `http://localhost:8000/#squad3`.

## 7. Relatório "como estava e como ficou"

**Quando fazer:** toda alteração feita **por nós** num canvas ou plano ganha um relatório, **por documento e por seção**. Isso vale para dois casos:

- a atualização dos fatores externos para a tabela final. Esses relatórios já existem, em PNG, em `squad3/<SIGLA>/mudancas/`;
- qualquer ajuste fora da padronização feita pelo squad (por exemplo, para encaixar algo que ficou fora do padrão).

**Como montar:**

1. Salve o `.docx` alterado como nova versão, com o motivo no nome, sem apagar a anterior.
2. Escreva o JSON de entrada em `squadN/<SIGLA>/mudancas/`, com o nome `<programa> - <seção>, como estava e como ficou.json`.
3. Rode:
   ```
   python -I modelagem-programas-llm/ferramentas/relatorio_mudancas.py "<arquivo.json>"
   ```
   Saem o `.html` e o `.pdf` com o mesmo nome, na mesma pasta. O PDF é impresso por um Chrome, Edge ou Chromium instalado (`--navegador CAMINHO` para indicar outro; `--sem-pdf` para gerar só o HTML).
4. O JSON e o PDF entram no repositório. O HTML pode ser gerado de novo a qualquer momento.
5. O PDF vai ao representante do squad junto com o documento alterado.
6. Cada linha marcada "confirmar com o squad" vira uma pendência no painel, **com o mesmo id** no relatório e no painel. O script avisa quando falta o id ou quando o id não está no painel.

**Formato do JSON:**

```json
{
 "programa": "AMD",
 "squad": "Squad 3",
 "documento": "Canvas da Estratégia",
 "secao": "Fatores externos",
 "versao_antes": "canvas de Editais v2",
 "versao_depois": "tabela final de fatores externos (27/11/2026)",
 "referencia": "tabela final",
 "arquivo": "Canvas da Estratégia AMD v.2 [consolidado] [FE atualizados].docx",
 "rotulos": {"item": ["fator", "fatores"], "mesmo item": "mesmo fator"},
 "grupos": [{"nome": "Oportunidades (OP)", "cor": "verde"}, {"nome": "Ameaças (AM)", "cor": "vermelho"}],
 "linhas": [
  {
   "grupo": "Ameaças (AM)",
   "codigo_antigo": "FE4.AM1",
   "texto_antigo": "Submissões com antecedência inferior aos 90 dias mínimos exigidos pelo regulamento.",
   "codigo_novo": "FE.AM12",
   "texto_novo": "Descumprimento de regras e contrapartidas pelos beneficiários do programa de CT&I",
   "categoria": "Grupo 2 · Cenário institucional/legal",
   "marcas": ["mesmo item", "confirmar com o squad", "comentário no .docx"],
   "justificativa": "Submissão fora do prazo mínimo = descumprimento de regras pelos beneficiários; está nos sinônimos.",
   "pendencia": "P4"
  }
 ],
 "conferencia": {
  "codigos_iguais_referencia": true,
  "sem_repeticao": true,
  "resto_sem_alteracao": true,
  "paginas_antes": 2,
  "paginas_depois": 2,
  "revisoes_pendentes": "As linhas antigas tinham marcas de revisão pendentes; a comparação usa o texto com essas revisões aceitas.",
  "comentarios_mantidos": "2 comentários da revisão anterior foram mantidos na linha nova correspondente."
 },
 "notas": ["Grupo: grande grupo da tabela, só para localizar o fator (não faz parte do código)."]
}
```

- Cada linha tem `grupo`, código e texto antigos, código e texto novos, `marcas`, `justificativa` (uma linha só) e, quando houver, `pendencia`. `categoria` (o subtítulo do item novo) é opcional.
- Linha **sem código novo**, mas com texto novo, aparece como "sem código" (a linha ficou no documento, sem código). Item novo não tem código nem texto antigo. Linha removida não tem código nem texto novo.
- `grupos` define a ordem e a cor das faixas (`verde`, `vermelho`, `azul`, `roxo`, `laranja`, `cinza`). Sem ele, os grupos seguem a ordem das linhas.
- `rotulos` adapta os textos à seção: `item` (singular e plural, usado nos contadores e no rodapé), `nao_pertence` (contador) e o rótulo de exibição de qualquer marca.

**Marcas permitidas:**

| Marca | Quando usar |
|---|---|
| mesmo item | o item novo tem o mesmo sentido do antigo |
| detalhe sai da linha | o sentido é o mesmo, mas um detalhe do texto antigo não cabe no código novo |
| não pertence a esta seção | o item não é desta seção (ex.: não é fator externo); fica sem código |
| item novo | o item não existia antes |
| removido | o item saiu do documento |
| confirmar com o squad | a escolha precisa ser validada pelo squad; exige o id da pendência |
| comentário no .docx | há um comentário no documento explicando a mudança |

**O rodapé "Conferido no .docx atualizado" registra as conferências feitas no documento alterado.** O script recusa o JSON se faltar alguma, ou se alguma estiver como `false` (com `--rascunho`, gera assim mesmo, marcado como RASCUNHO):

1. códigos e textos iguais aos da referência (`codigos_iguais_referencia`);
2. nenhum item repetido (`sem_repeticao`);
3. toda linha antiga com destino (calculado pelo script a partir das linhas);
4. resto do documento sem alteração (`resto_sem_alteracao`);
5. mesmo número de páginas (`paginas_antes`, `paginas_depois`; se mudar, o script avisa e o rodapé mostra os dois números);
6. como as revisões pendentes foram tratadas (`revisoes_pendentes`, texto);
7. quais comentários foram mantidos (`comentarios_mantidos`, texto).

Os relatórios não levam nome de pessoa.

## 8. Decisões já tomadas

Sobre os documentos e a modelagem:

- Documento com alterações controladas pendentes: modelar com tudo aceito e registrar ressalva.
- FE com código local (não da tabela final): ligar pelo sentido ao `FE.OPn`/`FE.AMn` como ressalva. FE que não é fator externo (efeito do programa) fica fora, como impede.
- Pergunta sem métrica, escopo ou método: entra só com o que tem (nome, `alinhaComResultado`) e vira impede. Anotação que não é pergunta fica fora.
- Métrica sem equivalente na ontologia: mantém o nome do plano. A padronização dos nomes vira ressalva para a equipe.
- Documento que não passou pela revisão de padronização: métrica com o mesmo sentido de uma da ontologia recebe o **nome** dela e mantém a **descrição do plano**, começando pelo título do plano. Métrica sem nome curto no plano recebe como nome o início da definição. Tudo isso vai numa ressalva de nomes para a equipe.
- Fonte de métrica que não existe: só a fonte fica fora (impede). A métrica entra se tiver outra fonte.
- Métrica sem fonte: fica fora (impede), mesmo quando a fonte é óbvia.
- Métrica repetida dentro do plano (citada em várias PA): uma instância só, citada por todas. Mesmo título com sentido diferente: duas instâncias e ressalva.
- Fórmulas: comentário `// Fórmula:` no `PA_<SIGLA>.oml`, exatamente como no documento. O detalhamento OpenMath ainda não foi decidido.
- `base:nome` do programa = sigla, ou o nome curto quando não há sigla (`Solano Trindade`). Sem sigla, a sigla da spec e a pasta são o nome curto sem espaço (`SolanoTrindade`). `base:descricao` parafraseia o objetivo geral.
- O número de cada programa (PR) vem dos documentos. Conflito de número é pendência.
- O catálogo novo de fatores externos (`fatoresExternos/fatoresExternos.oml`) convive com os 5 arquivos antigos de FE, que os programas fora dos squads ainda usam (os ids não colidem: `FE1.AM2` × `FE.AM2`). O destino dos arquivos antigos é decidido no merge final.
- A tabela final manda registrar o FE "sem complemento". Por isso `canvas:condicionadoPor` continua uma relação simples.

Sobre o processo:

- Os `.docx` ficam fora do repositório (seção 3). Entram no repositório as análises de padronização e os relatórios "como estava e como ficou", sem nome de pessoa.
- Correções em arquivos compartilhados da ontologia (parceiros, entradas, públicos, fontes, atividades, saídas, fatores externos), como as pendências G1 a G5 ou instâncias novas, entram nesta branch **só com autorização**, em commits separados dos commits dos programas.
- Nenhum arquivo de outro programa é editado sem autorização.

## 9. Ciclo de cada programa

Todo programa passa por estas fases, sempre na branch `padronizacao-squads`:

1. **Gerar.** Os `.docx` do programa vão para `documentos/squadN/<programa>/`, com cópia de segurança fora do repositório. Escreva a spec, gere os `.oml`, registre no bundle e rode o `owlReason` (0 falhas). Commit: `geração do .oml do <programa> (com pendências)`, com os `.oml`, o bundle, a spec e o `pendencias.json`.
2. **Conferir.** Relate o que entrou no `.oml`, o que ficou fora e por quê, no formato *feito / validar / mudado*. Atualize as pendências do programa no painel, conferindo o responsável de cada uma (seção 6). Republique o painel e envie ao representante do squad o link da aba do programa (ex.: `#squad1/SolanoTrindade`): o bloco "Para o squad resolver" é o que cabe a ele.
3. **Corrigir com o squad.**
   - Os `.docx` corrigidos pelo squad voltam para `documentos/`, com a versão no nome. A versão anterior não é apagada.
   - Quando a correção é feita por nós no `.docx`: nova versão com o motivo no nome e um relatório "como estava e como ficou" de cada seção alterada, em `squadN/<SIGLA>/mudancas/` (seção 7). O relatório vai ao representante do squad junto com o documento.
   - Cada "confirmar com o squad" do relatório vira uma pendência no painel, com o mesmo id.
   - Correções que dependem da ontologia (instância nova em arquivo compartilhado, alinhamento com o catálogo) só com autorização, em commit separado do commit do programa.
4. **Finalizar.** Extraia os documentos novos, ajuste a spec, gere de novo e rode o `owlReason`. Compare o `.oml` commitado com o novo. Marque como resolvidas as pendências corrigidas. O programa passa para `criado` quando não sobra nenhuma pendência que impede. Commit: `finalização do .oml do <programa>`, com os relatórios de mudança da rodada. Se precisar de mais de uma rodada com o squad, faça um commit por rodada.
5. **Registrar** no `CONTEXTO.md` do squad a fase em que o programa está e a versão dos documentos usada.

A `main` quase não recebe commits, então não há rotina de atualização. Antes de cada push, rode `git fetch` e confira se a `origin/main` andou. Se andou, combine com o time antes de trazer as mudanças para a branch.

## 10. Merge final

Quando todos os programas estiverem prontos:

1. Trazer a `main` mais recente para a branch e rodar o `owlReason`.
2. Conferir no painel que não sobrou nenhuma pendência que impede sem decisão do time.
3. Decidir o destino dos 5 arquivos antigos de fatores externos.
4. Conferir que o `README.md` e este `METODO.md` descrevem o método como ele ficou no fim.
5. Abrir a PR para a `main` explicando o catálogo novo de fatores externos, os programas criados e refeitos, a organização desta pasta (com os documentos fora do repositório) e onde estão as pendências (no painel e nos comentários `PENDENTE`/`RESSALVA` dos `.oml`).
6. Fazer o merge só depois da revisão do time.

## 11. Build

O plugin `oml` exige **Java 21**. Aponte o `JAVA_HOME` para um JDK ou JRE 21 só no comando. O Rosetta traz um, em `plugins/org.eclipse.justj.openjdk.hotspot.jre.full.<plataforma>_21.*/jre`.

Windows (PowerShell):

```powershell
$env:JAVA_HOME = "<pasta do Java 21>"; .\gradlew.bat owlReason --console=plain
```

Linux e macOS:

```bash
JAVA_HOME="<pasta do Java 21>" ./gradlew owlReason --console=plain
```

O esperado é `BUILD SUCCESSFUL` com 0 falhas. O relatório fica em `build/reports/reasoning.xml`. Os avisos sobre `formulas:valorMetrica` (punning) já existiam.

O `owlReason` **não** acusa métrica sem fonte (a restrição `min 1` não é checada em mundo aberto). Essa regra é conferida pelo gerador.

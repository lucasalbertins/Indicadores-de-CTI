# modelagem-programas-llm

Documentação e ferramentas do método usado para transformar os **canvas da estratégia** e os **planos de avaliação** padronizados dos squads nos `.oml` dos programas (`src/oml/.../description/programas/`). O que não dá para modelar volta para o time como pendência, num painel.

A pasta fica fora da build do Gradle: nada aqui é lido pelo `owlReason`.

**Comece pelo [`METODO.md`](METODO.md):** o caminho completo, onde colocar os documentos, como os códigos são resolvidos, o modelo de pendências, o relatório "como estava e como ficou", as decisões já tomadas, o ciclo de cada programa e o build.

## O que há em cada subpasta

| Pasta ou arquivo | Conteúdo |
|---|---|
| [`METODO.md`](METODO.md) | o método atual, para o time |
| [`ferramentas/`](ferramentas/) | `extrair.py` (texto dos `.docx`), `plano2spec.py` (rascunho do plano na spec), `gerar_oml.py` (gera os `.oml` e o painel) e `relatorio_mudancas.py` (relatório "como estava e como ficou" em HTML e PDF) |
| [`geral.json`](geral.json) | squads, ordem dos programas de cada um e pendências gerais (G*) entre o catálogo e a ontologia |
| [`painel/`](painel/) | painel de pendências: `index.html` (fixo) e `pendencias.json` (gerado pelo `gerar_oml.py`; não editar à mão) |
| [`referencias/`](referencias/) | catálogo de códigos (07/07/2026), tabela final de fatores externos (27/11/2026), inventário das métricas que já existem na ontologia, prompt de padronização do plano do Tecnova e, em `analises-padronizacao/`, as análises de padronização por squad com o quadro consolidado |
| `squad1/`, `squad3/`, ... | um por squad: `CONTEXTO.md` (programas, situação e registro), `_specs/<SIGLA>.json` (especificação de cada programa) e `<SIGLA>/mudancas/` (relatórios "como estava e como ficou" do programa) |
| `documentos/` | os `.docx` dos programas, em `squadN/<programa>/`. **Fica fora do git** (está no `.gitignore`); cada pessoa coloca ali os documentos que recebe |
| [`experimento-2026-08/`](experimento-2026-08/) | o experimento de agosto de 2026: um prompt único escrito para o BPP (`prompt.txt`), o material de entrada (`context/`), as saídas de vários modelos (`export/`) e a planilha de avaliação. É histórico e **não descreve o método atual** |

## Comandos mais usados

Na raiz do repositório:

```
python -I modelagem-programas-llm/ferramentas/extrair.py "<arquivo.docx>" <pasta_temporaria>/<prefixo>
python -I modelagem-programas-llm/ferramentas/gerar_oml.py <SIGLA>
python -I modelagem-programas-llm/ferramentas/gerar_oml.py --painel
python -I modelagem-programas-llm/ferramentas/relatorio_mudancas.py "<arquivo.json>"
```

Depois de gerar, valide com o `owlReason` (Java 21; ver a seção "Build" do `METODO.md`).

# Guia para o Claude: modelagem dos programas dos squads

Este guia é para uma sessão do Claude Code aberta num clone deste repositório, sem acesso às conversas em que o método foi montado. Ele diz como trabalhar: as regras, os passos, as decisões já tomadas e os erros que já aconteceram. O método em si, escrito para o time, está no [`METODO.md`](METODO.md). Este guia não o repete: ele aponta para a seção certa e acrescenta o que um agente precisa saber para não errar.

**Antes de qualquer ação:** leia este guia inteiro, depois o [`METODO.md`](METODO.md) e depois o `CONTEXTO.md` do squad em que vai trabalhar (`squad1/`, `squad3/`...). O `CONTEXTO.md` registra os programas, a fase de cada um, a versão dos documentos usada e o histórico. O estado atual está ali, e não neste guia.

## 1. O trabalho em uma frase

Os squads mandam o **canvas da estratégia** e o **plano de avaliação** de cada programa de CT&I em `.docx`. Nós conferimos e padronizamos os códigos pelo catálogo, escrevemos a spec do programa, geramos os `.oml` da ontologia e registramos como **pendência** tudo o que o time precisa corrigir. As pendências aparecem num painel. Tudo acontece na branch `padronizacao-squads`, que volta para a `main` uma única vez, no fim.

## 2. Regras

1. **Não altere arquivo existente sem pedido explícito de quem conduz a sessão.** Isso inclui problemas óbvios: aponte, não conserte. Vale em dobro para os arquivos compartilhados da ontologia (`description/parceirosChave/`, `entradas/`, `publicosAlvo/`, `fontesInformacao/`, `fatoresExternos/`, `atividadesChave.oml`, `saidas.oml` e todo o `vocabulary/`) e para os arquivos de outros programas. Uma instância nova num arquivo compartilhado exige autorização e entra num commit separado do commit do programa.
2. **Nunca entram no git:**
   - os `.docx` e a pasta `documentos/`;
   - comentários de revisão e nomes de pessoas (os documentos trazem nomes de quem revisou);
   - caminhos da sua máquina;
   - o `.html` dos relatórios (só o JSON e o PDF entram);
   - `.project`, `.settings/`, `build/`, `.gradle/` e `__pycache__/`.
3. **Commit e push só quando a pessoa pedir.** Antes de um push, rode `git fetch` e confira se a `origin/main` andou; se andou, avise antes de trazer as mudanças.
4. **Não edite `painel/pendencias.json` à mão.** As pendências moram nas specs (`squadN/_specs/<SIGLA>.json`) e, as gerais (`G*`), no `geral.json`. O `gerar_oml.py` reconstrói o painel.
5. **O painel publicado não é seu.** A versão online é atualizada por quem mantém a modelagem. Você confere o painel localmente (seção 5, passo 9) e avisa a pessoa de que há mudança para republicar.
6. **Os ids das pendências são únicos entre todos os squads.** A próxima é a seguinte à maior que existe no painel. Faça `git pull` antes de criar pendências e combine a faixa de ids com quem mantém a modelagem, para que duas pessoas não criem a mesma P em paralelo.
7. **Não invente código.** Ligue cada item à instância de mesmo sentido. Se não houver equivalente, pare e registre a pendência. O que fazer em cada caso está na seção 7.
8. **Não acrescente ao documento o que o squad não escreveu.** Padronizar é dar código e forma ao que está lá. Se faltar algo, a sugestão vai numa pendência ou num comentário, e o squad decide. No AMD, o squad pediu expressamente que nada fosse acrescentado ao canvas.
9. **Nunca apague a versão anterior de um documento.** Documento alterado por nós vira um arquivo novo, com o motivo entre colchetes no nome (ex.: `[padronizado][revisão Claude]`, `[FE da tabela final]`).

## 3. Preparar a máquina

1. Clone o repositório, mude para a branch `padronizacao-squads` e rode `git pull`.
2. **Python 3.** As ferramentas só usam a biblioteca padrão. Rode sempre com `python -I -X utf8 ...`: os textos têm acentos, e no Windows o console não é UTF-8.
3. **Java 21**, para o `owlReason`. Aponte o `JAVA_HOME` só no comando; o OML Rosetta traz um Java 21 (ver `METODO.md`, seção 11).
4. **Chrome ou Edge**, que o `relatorio_mudancas.py` usa para imprimir o PDF.
5. **Os documentos não estão no repositório.** Peça os `.docx` a quem mantém a modelagem (ou pegue-os no Drive do projeto) e coloque-os em `modelagem-programas-llm/documentos/squadN/<programa>/`, com os nomes de pasta e de arquivo como vieram. A pasta já está no `.gitignore`. Pergunte qual é a versão atual: os nomes trazem a versão (`v.2`, `v3`) e o motivo da alteração (`[revisão Claude]`, `[FE da tabela final]`), e o `fonte_canvas`/`fonte_plano` de cada spec diz qual arquivo foi usado.
6. Opcional, para ler PDFs e `.docx`: `pdftotext` (Poppler) e o Word ou o LibreOffice. Se a sessão tiver as skills de `docx` e `pdf`, use-as.

## 4. Onde está cada coisa

| Precisa de | Onde |
|---|---|
| O método, as decisões e o formato da spec e do relatório | [`METODO.md`](METODO.md) (seções 4, 6, 7 e 8) |
| Situação dos programas de um squad | `squadN/CONTEXTO.md` |
| Exemplos de spec | `squad3/_specs/BIA.json` (simples, com plano), `squad3/_specs/AMD.json` (plano completo), `squad3/_specs/Museus.json` (só canvas, documento padronizado por nós) |
| Códigos de PC, EN, PU, FI, MA, CE e RI | `referencias/catalogo-de-codigos.pdf` (Quadros 1 a 3, 7, 9, 10 e 11). O Quadro 6 é o exemplo de métrica com fórmula |
| Fatores externos | `referencias/tabela-final-fatores-externos.pdf` e, melhor para mapear, `src/.../description/fatoresExternos/fatoresExternos.oml`: cada fator tem a descrição completa, o oposto e os **sinônimos** |
| Instâncias que já existem | `src/oml/secti.pe.gov.br/indicador_cti/description/` (para conferir: `grep -n -A2 "instance PU1.2 " description/publicosAlvo/*.oml`) |
| Métricas que já existem | `referencias/metricas-existentes-na-ontologia.md` |
| Relatórios já feitos, como modelo | `squad3/<SIGLA>/mudancas/*.json` e `*.pdf` |

## 5. Fluxo A: gerar ou atualizar o `.oml` de um programa

Este é o ciclo do `METODO.md` (seções 4 e 9). Todos os comandos rodam na raiz do repositório.

1. **Extraia o documento** para uma pasta temporária **fora do repositório**:
   `python -I -X utf8 modelagem-programas-llm/ferramentas/extrair.py "squad3/<programa>/<arquivo>.docx" <tmp>/<prefixo>`.
   Saem três arquivos:
   - o `.aceito.txt`, que é o que se modela;
   - o `.marcado.txt`, com as revisões e as cores;
   - o `.comentarios.txt`, que traz nomes de pessoas: não copie nada dele para o repositório.
2. **Leia o documento inteiro.** Cor de fonte indica edição em andamento: vermelho = remover, verde = incluir. Os colchetes vermelhos dos resultados ficam.
3. **Confira cada código pelo texto, e não só pelo número.** Faça o grep da instância e compare. As regras de cada tipo de código estão no `METODO.md`, seção 5, e na seção 7 deste guia.
4. **Escreva ou ajuste a spec** em `squadN/_specs/<SIGLA>.json`.
   - Para o plano, há um rascunho automático: `python -I -X utf8 modelagem-programas-llm/ferramentas/plano2spec.py <prefixo>.aceito.txt`. Revise-o à mão.
   - Mantenha o formato do arquivo. Algumas specs têm um campo por linha (AMD, BPP, PIBIC, Tecnova); outras foram escritas à mão, mais compactas (BFP, BIA, Museus). Nestas, edite como texto, sem reformatar o arquivo inteiro.
5. **Programa novo:** acrescente a sigla em `ordem`, no squad dele, em `geral.json`.
6. **Gere:** `python -I -X utf8 modelagem-programas-llm/ferramentas/gerar_oml.py <SIGLA>`. O gerador para se um código não existir, se um FE não for da tabela final, se uma métrica não tiver fonte ou se um RE citado não existir. Leia a conferência "documento → instância" que ele imprime: é ali que se pega um item ligado à instância errada.
7. **Programa novo:** acrescente o `includes` do `.oml` (e do `PA_<SIGLA>.oml`) em `src/.../description/bundle.oml`, junto dos programas da mesma categoria.
8. **Valide:** `owlReason` (`METODO.md`, seção 11). O resultado aceito é `BUILD SUCCESSFUL` com 0 falhas em `build/reports/reasoning.xml`. Os avisos sobre `formulas:valorMetrica` já existiam.
9. **Veja o painel localmente:** `python -m http.server 8000 -d modelagem-programas-llm/painel` e abra `http://localhost:8000/#squad3/<SIGLA>`.
10. **Commit, se a pessoa pedir:**
    - mensagem `geração do .oml do <programa> (com pendências)` ou `finalização do .oml do <programa>`;
    - o commit leva a spec, os `.oml`, o bundle, o `geral.json`, o `pendencias.json` e os relatórios de mudança (JSON e PDF);
    - o registro no `CONTEXTO.md` do squad vai junto ou num commit logo depois.

## 6. Fluxo B: nós padronizamos o documento

Use este fluxo quando o documento chega fora do padrão e a pessoa pede para padronizá-lo, e não só para modelá-lo. Exemplo: o canvas do Museus, que veio sem nenhum código, em 22/12/2026. Ver o `squad3/_specs/Museus.json` e o relatório em `squad3/Museus/mudancas/`.

O squad **não entende sugestões deixadas só em comentários**: ele quer o documento já ajustado. Por isso, entregue sempre:
1. uma nova versão do `.docx`;
2. o relatório "como estava e como ficou" em PDF;
3. as pendências no painel.

### 6.1 O formato de um canvas padronizado

Copie de um canvas que já está no padrão (os `[FE da tabela final]` do Squad 3):

1. **Títulos das seções:**
   - `Parceiros-chave (PC)`, `Entradas (EN)`, `Público-alvo (PU)` com `DIRETOS (DI):` e `INDIRETOS (IN):`;
   - `Atividades-chave (AC)`, `Fatores-externos (FE)` com `OPORTUNIDADES (OP):` e `AMEAÇAS (AM):`;
   - `Saídas das atividades (SA)` e `Resultados (RE) [Objetivo(s) Específico(s) associado]`.
2. **Uma linha por item:**
   - a linha tem o código **em negrito**, a descrição abreviada do catálogo, `;` no fim, e `.` no último item da seção (ex.: **`PC3.1`** `ICT em geral;`);
   - os públicos levam o prefixo `PU.DI`/`PU.IN` (ex.: **`PU.DI1.10`** `Estudantes de graduação;`);
   - os fatores externos levam o código da tabela com ponto (ex.: **`FE.OP5.`** `Integração com políticas, estratégias e agendas nacionais e internacionais;`).
3. **Itens com texto do próprio programa:** atividades, saídas, objetivos e resultados mantêm o texto do squad e só ganham o número em negrito: **`AC1.`**, **`SA1.`**, **`OB.GE.`**, **`OB.ES1.`**, **`RE.CP1.`**.
4. **Resultados:**
   - cada resultado é `texto; [OB.ES{1,3}]`, com o colchete em **negrito vermelho**;
   - os prazos ficam no formato `CURTO PRAZO (CP) [janela]:`.

### 6.2 Como aplicar: alterações controladas do Word

A nova versão leva **alterações controladas com o autor "Claude"**. Assim, "rejeitar tudo" no Word devolve o original e "aceitar tudo" dá o documento padronizado. Edite o `word/document.xml` direto, mudando só os parágrafos necessários e copiando todo o resto byte a byte:

```xml
<!-- texto apagado: o run original, com w:t trocado por w:delText -->
<w:del w:id="901" w:author="Claude" w:date="2026-12-22T12:00:00Z"><w:r><w:rPr>...</w:rPr><w:delText xml:space="preserve">texto antigo</w:delText></w:r></w:del>
<!-- texto inserido -->
<w:ins w:id="902" w:author="Claude" w:date="2026-12-22T12:00:00Z"><w:r><w:rPr><w:b w:val="1"/><w:bCs w:val="1"/><w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr><w:t xml:space="preserve">PC1.1</w:t></w:r></w:ins>
<!-- parágrafo novo: a marca de parágrafo também é inserida (w:ins dentro do rPr do pPr) -->
<w:p><w:pPr>...<w:rPr><w:ins w:id="903" w:author="Claude" w:date="..."/>...</w:rPr></w:pPr><w:ins ...>...</w:ins></w:p>
<!-- parágrafo que deve sumir: apague o texto e a marca (w:del vazio dentro do rPr do pPr) -->
```

Cuidados:
- Para apagar só parte de um run, divida-o em pedaços com o mesmo `rPr`.
- O texto vem com entidades XML (`&amp;`). Desfaça o escape para comparar e refaça-o ao gravar.
- Nos `.docx` exportados do Google Docs, parte do texto pode estar dentro de `<w:hyperlink>`. Um `w:del` dentro do hyperlink é válido.
- Para gravar o `.zip`, crie um `ZipInfo` novo para cada entrada. Reaproveitar o `ZipInfo` do arquivo de origem corrompe o zip ("Bad magic number").
- Os comentários precisam de três coisas: o `word/comments.xml`, a relação em `word/_rels/document.xml.rels` com o `Override` em `[Content_Types].xml`, e as marcas `commentRangeStart`/`commentRangeEnd`/`commentReference` no parágrafo.
- Comentários são só apoio: curtos e apenas nos pontos a decidir, cada um com o id da pendência (ex.: "Confirmar (P91)").

### 6.3 Conferir antes de entregar

1. **Rejeitar tudo = original.** Remova os `w:ins` e os parágrafos com marca inserida, desfaça os `w:del` e compare o texto de cada parágrafo com o do original. Tem de ser idêntico.
2. **Aceitar tudo = esperado.** Leia o texto final inteiro. O `extrair.py` no arquivo novo faz isso.
3. **Abra no Word ou no LibreOffice.** O arquivo tem de abrir sem erro e manter o número de páginas. Confira a quantidade de comentários e de revisões.
4. **Copie o arquivo novo para a pasta de backup** que o time usa fora do repositório. Pergunte qual é.

### 6.4 O relatório "como estava e como ficou"

O formato do JSON está no `METODO.md`, seção 7.

1. **Um relatório por documento e por seção alterada.** Se a padronização mexeu no documento inteiro, faça um relatório só, com uma faixa (`grupos`) por seção, como no do Museus: a conferência "resto do documento sem alteração" só faz sentido assim.
2. **Use as marcas certas.** `mesmo item`, `detalhe sai da linha`, `confirmar com o squad` (sempre com `pendencia`), `comentário no .docx`, `item novo`, `removido` e `não pertence a esta seção`. A linha que ficou sem código vai sem `codigo_novo` e com `texto_novo`.
3. **Rode a ferramenta com caminho absoluto:** `python -I -X utf8 modelagem-programas-llm/ferramentas/relatorio_mudancas.py "<caminho absoluto do .json>"`. Com caminho relativo, o navegador falha ao gravar o PDF ("Failed to write file"). É um defeito conhecido, ainda não corrigido.
4. **Confira o PDF gerado** (abra ou renderize as páginas). Entram no git o JSON e o PDF.
5. **Registre cada "confirmar com o squad"** como pendência na spec, com o mesmo id do relatório.

### 6.5 Atualização só dos fatores externos

Em 21/12/2026, os canvas do Squad 3 passaram a usar a tabela final de fatores externos. Isso foi feito por cor de fonte, e não por alteração controlada:
- as linhas antigas ficaram em vermelho (`FF0000`): código em negrito e texto;
- as novas entraram em verde (`00B050`), com o código e o texto da tabela, ordenadas por código, depois da última linha de cada grupo (OP, AM);
- os comentários que ficaram obsoletos foram removidos.

O squad lê: vermelho sai, verde entra.

## 7. Como mapear: o que já foi decidido

1. **PC, EN, PU, FI e MA:**
   - Use o código do catálogo, conferindo o texto com a instância.
   - A numeração diverge entre catálogo e ontologia em EN2.3–EN2.7 e EN5.7 (pendência geral G5, ressalva).
   - Item que tem dois sentidos vira duas linhas, com dois códigos. Ex.: "Secretarias de Educação (Estadual e Municipais)" → `PC1.3` e `PC1.11`; "Iniciativa privada e Governo" → `PU.IN3.2`, `PU.IN2.2` e `PU.IN2.3`.
2. **Público direto ou indireto:** tire o `DI`/`IN` para achar a instância (`PU.DI1.2` → `PU1.2`). Direto ou indireto vai no `base:tipo` do `direcionadoA`. Siga a seção do canvas, sem chutar.
3. **Fatores externos:**
   - Só os 51 da tabela final (`FE.OPn`, `FE.AMn`), ligados pelo sentido.
   - Use a descrição e os sinônimos do `fatoresExternos.oml`. Um erro já aconteceu por não olhar os sinônimos: o "integração do fomento a atividades econômicas estratégicas" do Tecnova está nos sinônimos do `FE.OP4`, e não no `FE.OP2`.
   - Regra interna do próprio programa (ex.: "vigência mínima de 90 dias para substituição") não é fator externo: sai da linha.
   - Efeito do próprio programa listado como fator fica fora (impede).
   - A tabela é fechada: o que não cabe nela é pendência do squad.
4. **Atividades e saídas:**
   - A numeração é local de cada canvas. Mapeie pelo sentido para `atividadesChave.oml` (AC1–AC39) e `saidas.oml` (SA1–SA49).
   - Os programas de bolsa da FACEPE repetem quase o mesmo bloco: AC1–AC4, AC6 e AC7; SA1–SA4, SA6 e SA7 (ver `BIA.json`).
   - Sem equivalente, é pendência da equipe de modelagem: criar instância exige autorização.
5. **"Pesquisadores orientadores/coordenadores":** BFP, BIA, BPP e PIBIC usam o `PU1.2` (com doutorado). Quando o documento não diz, ligue ao `PU1.2` e peça confirmação.
6. **Objetivos dos resultados escritos por prazo** (`[OB.ES1,3]` no título do prazo): cada resultado do prazo fica com todos esses objetivos, e o squad confirma ou detalha (ressalva).
7. **Item legítimo que falta no catálogo** (ex.: museus e espaços científico-culturais): fica fora do `.oml` como **impede**, com `quem: Modelagem`. A equipe mantém o catálogo e cria o código, com autorização; depois, o squad põe o código no documento.
8. **Número do programa (`PRnn`):**
   - O número vem dos documentos.
   - Se faltar, use um número livre como provisório e registre uma pendência. O Museus está com o PR30 provisório.
   - Antes de escolher, confira os números em uso: `grep -rhoE "instance PR[0-9]+ " src/oml`, mais as análises de padronização em `referencias/analises-padronizacao/`.
9. **Gravidade:** **impede** = o item fica fora do `.oml`; **ressalva** = o item entra, com a suposição registrada num comentário `// RESSALVA (Pnn)`. A tabela com exemplos está no `METODO.md`, seção 6, e a divisão entre `Squad` e `Modelagem`, logo abaixo dela.
10. **Métricas** (planos):
    - Reaproveite o nome e a descrição de uma métrica que já exista (`referencias/metricas-existentes-na-ontologia.md`).
    - Não declare a mesma métrica duas vezes no mesmo plano.
    - Só a métrica composta (taxa, média, índice) leva fórmula, no formato do Quadro 6 do catálogo: nomes das métricas simples, "× 100" nas taxas e "Onde:".
    - Por enquanto, a fórmula entra no `.oml` só como comentário (`// Fórmula:`).

## 8. Erros que já aconteceram

1. Ligar pelo número, e não pelo sentido. O `PBPG.oml` e o antigo `BPP.oml` ligavam FE, AC e SA pelo código literal a itens de outro sentido. Não os use como modelo para esses códigos.
2. Usar caminho relativo no `relatorio_mudancas.py` (seção 6.4).
3. Gravar a saída do `extrair.py` dentro do repositório: o arquivo de comentários traz nomes.
4. Supor que um documento longo tem conteúdo duplicado sem conferir os códigos e os textos. O plano-modelo do BFP pareceu ter páginas demais, mas não havia duplicação: as travas de tabela "manter com o próximo" e "não permitir quebra de linha entre páginas" custavam uma página.
5. Estimar páginas fora do Word. Google Docs e outros visualizadores paginam diferente.
6. Mudar o fim de linha de um arquivo. No repositório tudo é LF, mas no Windows, com `core.autocrlf=true`, a cópia de trabalho pode estar em CRLF. Edite preservando o fim de linha que o arquivo tem na sua cópia: se ele mudar, o `git diff` mostra o arquivo inteiro como alterado. O `gerar_oml.py` já preserva o CRLF de um `.oml` que o tenha.

## 9. Como responder à pessoa

- **Em português, no formato feito / validar / mudado:** listas numeradas, cada item com abertura em negrito, sem caixas.
- **Separe** o que você decidiu (e por quê) do que o squad precisa confirmar.
- **Diga o resultado do `owlReason`** com os números, e nunca dê algo como pronto sem ele.
- **Termine perguntando**, em parágrafo próprio, o que depende de autorização: commit, push, edição de arquivo compartilhado.

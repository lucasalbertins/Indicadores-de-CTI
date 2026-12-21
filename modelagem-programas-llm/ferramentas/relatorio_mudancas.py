"""Gera o relatório "como estava e como ficou" de uma seção de canvas ou plano que nós alteramos.

Uso (na raiz do repositório):
    python -I modelagem-programas-llm/ferramentas/relatorio_mudancas.py <entrada.json> [opções]

Opções:
    --saida PASTA        onde gravar o HTML e o PDF (padrão: a pasta do JSON)
    --sem-pdf            grava só o HTML
    --rascunho           aceita conferência incompleta e marca o relatório como RASCUNHO
    --navegador CAMINHO  Chrome, Edge ou Chromium usado para imprimir o PDF (padrão: procura um instalado)

A entrada é um JSON por documento e seção (formato no METODO.md, seção "Relatório como estava e como
ficou"). A saída é "<programa> - <seção>, como estava e como ficou" em .html e .pdf, no visual do
relatório de fatores externos do AMD. Cada "confirmar com o squad" deve ter o id da pendência do painel
(painel/pendencias.json); o script avisa quando falta o id ou quando o id não está no painel.
"""
import html, json, os, pathlib, re, shutil, subprocess, sys, tempfile, time

sys.stdout.reconfigure(encoding='utf-8')
BASE = pathlib.Path(__file__).resolve().parents[1]
PAINEL = BASE / 'painel/pendencias.json'

MARCAS = {  # marca -> (classe css, rótulo padrão)
    'mesmo item': ('mesmo', 'mesmo item'),
    'detalhe sai da linha': ('detalhe', 'detalhe sai da linha'),
    'não pertence a esta seção': ('fora', 'não pertence a esta seção'),
    'item novo': ('novo', 'item novo'),
    'removido': ('removido', 'removido'),
    'confirmar com o squad': ('confirmar', 'confirmar com o squad'),
    'comentário no .docx': ('comentario', 'comentário no .docx'),
}
ROTULOS_PADRAO = {
    'item': ['item', 'itens'],
    'nao_pertence': ['linha que não pertence a esta seção', 'linhas que não pertencem a esta seção'],
}
CORES = {  # nome -> (cor forte, fundo da faixa)
    'verde': ('#0f766e', '#e6f3f0'), 'vermelho': ('#b42318', '#fbeae7'), 'azul': ('#1d4ed8', '#e8effc'),
    'roxo': ('#6d28d9', '#f1ebfd'), 'laranja': ('#c2410c', '#fdeee5'), 'cinza': ('#475467', '#f2f4f7'),
}
OBRIGATORIOS = ('programa', 'squad', 'documento', 'secao', 'versao_antes', 'versao_depois', 'referencia',
                'arquivo', 'linhas', 'conferencia')
CONFERENCIA = ('codigos_iguais_referencia', 'sem_repeticao', 'resto_sem_alteracao', 'paginas_antes',
               'paginas_depois', 'revisoes_pendentes', 'comentarios_mantidos')


class Erro(Exception):
    pass


def e(t):
    return html.escape(str(t), quote=True)


def plural(n, par):
    return f'{n} {par[0] if n == 1 else par[1]}'


def validar(d, rascunho):
    erros, avisos = [], []
    for k in OBRIGATORIOS:
        if k not in d or d[k] in ('', None, []):
            erros.append(f'campo obrigatório ausente: {k}')
    if erros:
        raise Erro('\n  - '.join([''] + erros))
    rot = d.get('rotulos', {})
    for k in rot:
        if k not in MARCAS and k not in ROTULOS_PADRAO:
            erros.append(f'rótulo desconhecido em "rotulos": {k}')
    for i, l in enumerate(d['linhas'], 1):
        onde = f"linha {i} ({l.get('codigo_antigo') or l.get('codigo_novo') or l.get('texto_novo', '')[:30]})"
        if not l.get('grupo'):
            erros.append(f'{onde}: falta "grupo"')
        for m in l.get('marcas', []):
            if m not in MARCAS:
                erros.append(f'{onde}: marca não permitida "{m}" (permitidas: {", ".join(MARCAS)})')
        j = l.get('justificativa', '')
        if not j:
            erros.append(f'{onde}: falta "justificativa"')
        elif '\n' in j:
            erros.append(f'{onde}: a justificativa deve ter uma linha só')
        elif len(j) > 300:
            avisos.append(f'{onde}: justificativa longa ({len(j)} caracteres)')
        antigo = l.get('codigo_antigo') or l.get('texto_antigo')
        novo = l.get('codigo_novo') or l.get('texto_novo')
        marcas = l.get('marcas', [])
        if 'item novo' in marcas and antigo:
            erros.append(f'{onde}: "item novo" não pode ter código ou texto antigo')
        if 'removido' in marcas and novo:
            erros.append(f'{onde}: "removido" não pode ter código ou texto novo')
        if not antigo and 'item novo' not in marcas:
            erros.append(f'{onde}: linha sem código nem texto antigo precisa da marca "item novo"')
        if antigo and not novo and 'removido' not in marcas:
            msg = f'{onde}: linha antiga sem destino (falta o item novo ou a marca "removido")'
            (avisos if rascunho else erros).append(msg)
        if 'confirmar com o squad' in marcas and not l.get('pendencia'):
            avisos.append(f'{onde}: "confirmar com o squad" sem id de pendência (o mesmo id vai no painel)')
    c = d['conferencia']
    for k in CONFERENCIA:
        if c.get(k) in (None, ''):
            msg = f'conferência: falta "{k}"'
            (avisos if rascunho else erros).append(msg)
    for k in ('codigos_iguais_referencia', 'sem_repeticao', 'resto_sem_alteracao'):
        if c.get(k) is False:
            msg = f'conferência: "{k}" está false; o .docx ainda não está pronto'
            (avisos if rascunho else erros).append(msg)
    if c.get('paginas_antes') and c.get('paginas_depois') and c['paginas_antes'] != c['paginas_depois']:
        avisos.append(f"conferência: o número de páginas mudou ({c['paginas_antes']} → {c['paginas_depois']})")
    ids = {l['pendencia'] for l in d['linhas'] if l.get('pendencia')}
    if ids and PAINEL.exists():
        no_painel = {p['id'] for p in json.loads(PAINEL.read_text(encoding='utf-8'))['pendencias']}
        for p in sorted(ids - no_painel):
            avisos.append(f'pendência {p} não está em painel/pendencias.json')
    if erros:
        raise Erro('\n  - '.join([''] + erros))
    return avisos


CSS = """
*{box-sizing:border-box}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;padding:48px 56px;font-family:"Segoe UI",system-ui,-apple-system,"Helvetica Neue",Arial,sans-serif;
 color:#1d2939;background:#fff;font-size:14px;line-height:1.45}
main{max-width:1320px;margin:0 auto}
.olho{font-size:12.5px;font-weight:600;letter-spacing:.09em;text-transform:uppercase;color:#475467}
h1{font-size:32px;line-height:1.15;margin:6px 0 4px;color:#101828;letter-spacing:-.01em}
.sub{color:#475467;margin:0 0 20px}
.rascunho{display:inline-block;margin:0 0 14px;padding:4px 10px;border-radius:6px;background:#fee4e2;color:#912018;font-weight:700}
.cont{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 26px}
.cont div{border:1px solid #e4e7ec;border-radius:9px;padding:10px 16px 9px;min-width:110px}
.cont b{display:block;font-size:24px;line-height:1.1;color:#101828}
.cont span{color:#475467}
.cont .alerta{background:#fff8e6;border-color:#f2d27a}
.grade{display:grid;grid-template-columns:minmax(0,41fr) 36px minmax(0,57fr);gap:10px 0;align-items:stretch}
.cab{font-size:12.5px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#475467;padding:0 2px 6px}
.faixa{grid-column:1/-1;border-radius:8px;padding:9px 16px;font-weight:700;font-size:17px;margin-top:12px}
.linha{display:contents}
.antes,.depois{border-radius:8px;padding:12px 16px;break-inside:avoid}
.antes{background:#f2f4f7;color:#344054}
.antes code{font-family:Consolas,"SFMono-Regular",Menlo,monospace;font-size:12.5px;color:#667085;text-decoration:line-through;margin-right:6px}
.antes .vazio{font-style:italic;color:#98a2b3}
.seta{display:flex;align-items:center;justify-content:center;color:#98a2b3;font-size:18px}
.depois{background:#fff;border:1px solid #e4e7ec;border-left-width:4px}
.depois .cod{font-weight:700;margin-right:6px}
.depois.semcod{background:#fffbeb;border-color:#f6e7b4;border-left-color:#ca8a04}
.depois.semcod .cod{color:#a16207}
.depois.semcod .txt{font-style:italic;color:#713f12}
.depois.rem{background:#f9fafb;border-left-color:#98a2b3}
.depois.rem .cod{color:#475467}
.meta{margin:6px 0 5px;display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.cat{font-weight:600;color:#475467;font-size:13px;margin-right:2px}
.chip{display:inline-block;border-radius:999px;padding:1px 10px;font-size:12.5px;font-weight:500;border:1px solid transparent}
.chip.mesmo{background:#e9eef5;color:#1e3a5f}
.chip.detalhe{background:#e1ecfb;color:#1e4f91}
.chip.fora{background:#fde8e8;color:#9b1c1c}
.chip.novo{background:#e3f5ea;color:#146c3a}
.chip.removido{background:#eceff3;color:#475467}
.chip.confirmar{background:#fdf0c4;color:#7a5a00;border-color:#f2d27a}
.chip.comentario{background:transparent;color:#7a5a00;border:1px dashed #d9b44a}
.just{color:#475467;font-size:13px}
footer{margin-top:28px;border-top:1px solid #e4e7ec;padding-top:14px;color:#475467;font-size:13px}
footer p{margin:0 0 4px}
footer .ok{color:#15803d;font-weight:700}
footer .falha{color:#b42318;font-weight:700}
@page{size:A4 landscape;margin:11mm}
@media print{body{padding:0;font-size:13px}main{max-width:none}h1{font-size:28px}.antes,.depois{break-inside:avoid}}
"""


def montar(d, rascunho):
    rot = {**ROTULOS_PADRAO, **{k: v for k, v in d.get('rotulos', {}).items() if k in ROTULOS_PADRAO}}
    rot_marca = {m: d.get('rotulos', {}).get(m, MARCAS[m][1]) for m in MARCAS}
    linhas = d['linhas']
    grupos = []
    for l in linhas:
        if l['grupo'] not in grupos:
            grupos.append(l['grupo'])
    cor_grupo = {g['nome']: g['cor'] for g in d.get('grupos', [])}
    paleta = list(CORES)
    cores = {g: CORES.get(cor_grupo.get(g), CORES[paleta[i % len(paleta)]]) for i, g in enumerate(grupos)}

    tem = lambda l, m: m in l.get('marcas', [])
    antigas = [l for l in linhas if l.get('codigo_antigo') or l.get('texto_antigo')]
    com_destino = [l for l in antigas if l.get('codigo_novo') or l.get('texto_novo') or tem(l, 'removido')]
    depois = {l['codigo_novo'] for l in linhas if l.get('codigo_novo')}
    fora = [l for l in linhas if tem(l, 'não pertence a esta seção')]
    confirmar = [l for l in linhas if tem(l, 'confirmar com o squad') and not tem(l, 'não pertence a esta seção')]
    novos = [l for l in linhas if tem(l, 'item novo')]
    removidos = [l for l in linhas if tem(l, 'removido')]
    item = rot['item']
    cont = [(len(antigas), ['linha antes', 'linhas antes'], ''),
            (len(depois), [f'{item[0]} depois', f'{item[1]} depois'], '')]
    if novos:
        cont.append((len(novos), [f'{item[0]} novo', f'{item[1]} novos'], ''))
    if removidos:
        cont.append((len(removidos), ['linha removida', 'linhas removidas'], ''))
    if fora:
        cont.append((len(fora), rot['nao_pertence'], 'alerta'))
    if confirmar:
        cont.append((len(confirmar), ['ponto a validar com o squad', 'pontos a validar com o squad'], 'alerta'))

    H = ['<!DOCTYPE html>', '<html lang="pt-BR"><head><meta charset="utf-8">',
         f"<title>{e(d['programa'])}: como estava e como ficou ({e(d['secao'].lower())})</title>",
         f'<style>{CSS}</style></head><body><main>',
         f"<div class=\"olho\">{e(d['squad'])} · {e(d['documento'])} · {e(d['secao'])}</div>",
         f"<h1>{e(d['programa'])}: como estava e como ficou</h1>",
         f"<p class=\"sub\">Antes: {e(d['versao_antes'])} · Depois: {e(d['versao_depois'])}</p>"]
    if rascunho:
        H.append('<div class="rascunho">RASCUNHO: conferência incompleta</div>')
    H.append('<div class="cont">' + ''.join(
        f'<div class="{c}"><b>{n}</b><span>{e(par[0] if n == 1 else par[1])}</span></div>' for n, par, c in cont) + '</div>')
    H.append('<div class="grade"><div class="cab">Como estava</div><div></div><div class="cab">Como ficou</div>')
    for g in grupos:
        forte, fundo = cores[g]
        H.append(f'<div class="faixa" style="background:{fundo};color:{forte}">{e(g)}</div>')
        for l in [x for x in linhas if x['grupo'] == g]:
            if l.get('codigo_antigo') or l.get('texto_antigo'):
                a = (f"<code>{e(l['codigo_antigo'])}</code>" if l.get('codigo_antigo') else '') + e(l.get('texto_antigo', ''))
            else:
                a = '<span class="vazio">(não existia)</span>'
            classe, cor = 'depois', forte
            if tem(l, 'removido'):
                classe += ' rem'
                topo = '<span class="cod">removido</span>'
            elif l.get('codigo_novo'):
                topo = f"<span class=\"cod\" style=\"color:{forte}\">{e(l['codigo_novo'])}</span><span class=\"txt\">{e(l.get('texto_novo', ''))}</span>"
            else:
                classe += ' semcod'
                cor = '#ca8a04'
                topo = f"<span class=\"cod\">sem código</span><span class=\"txt\">{e(l.get('texto_novo', ''))}</span>"
            chips = []
            for m in l.get('marcas', []):
                txt = rot_marca[m]
                if m == 'confirmar com o squad' and l.get('pendencia'):
                    txt += f" · {l['pendencia']}"
                chips.append(f'<span class="chip {MARCAS[m][0]}">{e(txt)}</span>')
            meta = (f"<span class=\"cat\">{e(l['categoria'])}</span>" if l.get('categoria') else '') + ''.join(chips)
            estilo = '' if 'semcod' in classe else f' style="border-left-color:{cor if "rem" not in classe else "#98a2b3"}"'
            H.append(f'<div class="linha"><div class="antes">{a}</div><div class="seta">→</div>'
                     f'<div class="{classe}"{estilo}><div>{topo}</div>'
                     + (f'<div class="meta">{meta}</div>' if meta else '')
                     + f"<div class=\"just\">{e(l['justificativa'])}</div></div></div>")
    H.append('</div>')

    c = d['conferencia']

    def item_conf(ok, texto):
        return texto if ok else f'<span class="falha">NÃO CONFERIDO: {texto}</span>'
    pa, pd = c.get('paginas_antes'), c.get('paginas_depois')
    pags = (f'abre no Word com {pd} páginas, como antes' if pa == pd else f'abre no Word com {pd} páginas (antes: {pa})')
    itens = [item_conf(c.get('codigos_iguais_referencia') is True, f"códigos e textos idênticos aos da {e(d['referencia'])}"),
             item_conf(c.get('sem_repeticao') is True, f'nenhum {e(item[0])} repetido'),
             item_conf(len(com_destino) == len(antigas), f'{len(com_destino)} de {len(antigas)} linhas antigas com destino'),
             item_conf(c.get('resto_sem_alteracao') is True, 'resto do documento sem nenhuma alteração'),
             item_conf(bool(pa and pd), pags)]
    F = [f'<footer><p><span class="ok">Conferido no .docx atualizado:</span> {" · ".join(itens)}.</p>']
    for k in ('revisoes_pendentes', 'comentarios_mantidos'):
        F.append(f'<p>{e(c[k])}</p>' if c.get(k) else f'<p><span class="falha">NÃO CONFERIDO: {k.replace("_", " ")}</span></p>')
    ids = []
    for l in linhas:
        if l.get('pendencia') and l['pendencia'] not in ids:
            ids.append(l['pendencia'])
    if ids:
        F.append(f"<p>Pendências no painel: {e(', '.join(ids))}.</p>")
    F.append(f"<p>Arquivo: {e(d['arquivo'])}</p>")
    for n in d.get('notas', []):
        F.append(f'<p>{e(n)}</p>')
    F.append('</footer>')
    return '\n'.join(H + F + ['</main></body></html>\n'])


def achar_navegador(explicito=None):
    cand = [explicito, os.environ.get('NAVEGADOR')]
    cand += [shutil.which(n) for n in ('msedge', 'chrome', 'google-chrome', 'google-chrome-stable', 'chromium',
                                       'chromium-browser', 'microsoft-edge')]
    for base in filter(None, (os.environ.get(k) for k in ('PROGRAMFILES(X86)', 'PROGRAMFILES', 'LOCALAPPDATA'))):
        cand += [os.path.join(base, 'Microsoft', 'Edge', 'Application', 'msedge.exe'),
                 os.path.join(base, 'Google', 'Chrome', 'Application', 'chrome.exe')]
    cand += ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
             '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
             '/Applications/Chromium.app/Contents/MacOS/Chromium']
    for c in cand:
        if c and os.path.isfile(c):
            return c
    return None


def imprimir_pdf(nav, arq_html, arq_pdf, espera=90):
    """imprime com o navegador em modo headless. O Edge no Windows devolve o controle antes de gravar o PDF,
    então espera o arquivo aparecer e parar de crescer."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as perfil:
        r = subprocess.run([nav, '--headless=new', '--disable-gpu', '--no-first-run', '--no-default-browser-check',
                            f'--user-data-dir={perfil}', '--no-pdf-header-footer', '--print-to-pdf-no-header',
                            f'--print-to-pdf={arq_pdf}', arq_html.resolve().as_uri()],
                           capture_output=True, timeout=180)
        fim, tam = time.time() + espera, -1
        while time.time() < fim:
            if arq_pdf.exists() and arq_pdf.stat().st_size > 0 and arq_pdf.stat().st_size == tam:
                break
            tam = arq_pdf.stat().st_size if arq_pdf.exists() else -1
            time.sleep(1)
    if not arq_pdf.exists() or arq_pdf.stat().st_size == 0:
        raise Erro(f'o navegador não gerou o PDF (código {r.returncode}): {r.stderr.decode(errors="replace")[-400:]}')


def main(args):
    if not args or args[0].startswith('-'):
        print(__doc__)
        return 2
    entrada = pathlib.Path(args[0])
    saida = pathlib.Path(args[args.index('--saida') + 1]) if '--saida' in args else entrada.parent
    nav = args[args.index('--navegador') + 1] if '--navegador' in args else None
    rascunho = '--rascunho' in args
    d = json.loads(entrada.read_text(encoding='utf-8'))
    avisos = validar(d, rascunho)
    nome = re.sub(r'[\\/:*?"<>|]', '-', f"{d['programa']} - {d['secao'].lower()}, como estava e como ficou")
    saida.mkdir(parents=True, exist_ok=True)
    arq_html = saida / f'{nome}.html'
    arq_html.write_text(montar(d, rascunho), encoding='utf-8', newline='\n')
    print(f'escrito {arq_html}')
    if '--sem-pdf' not in args:
        exe = achar_navegador(nav)
        if not exe:
            raise Erro('nenhum Chrome, Edge ou Chromium encontrado; use --navegador CAMINHO ou --sem-pdf')
        arq_pdf = saida / f'{nome}.pdf'
        if arq_pdf.exists():
            arq_pdf.unlink()
        imprimir_pdf(exe, arq_html, arq_pdf)
        print(f'escrito {arq_pdf}')
    for a in avisos:
        print('AVISO', a)
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except Erro as ex:
        print('ERRO', ex)
        sys.exit(1)

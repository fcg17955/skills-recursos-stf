# -*- coding: utf-8 -*-
"""Ensaio de regressao do conferidor: python teste_regressao.py caminho/do/conferir_quadro_de_prova.py
Autos ficticios. Cada caso traz o codigo de saida esperado; o ensaio devolve 1 se algum divergir."""
from pathlib import Path
import subprocess, sys, tempfile
script = Path(sys.argv[1]).resolve()
d = 'O recurso foi apresentado fora do prazo.'
p = 'O protocolo foi realizado dentro do prazo.'
fake = 'O protocolo foi cancelado por fraude.'
h = '|Decisao|Local|Registro|Local|Prova|\n|---|---|---|---|---|\n'
pg = lambda *ps: ''.join('=== Página %d ===\n%s\n' % (i + 1, t) for i, t in enumerate(ps))
def row(a=d, b=p, x='decisao p. 1', y='certidao p. 1', z='Tempestivo'):
    return '|"%s"|%s|%s|%s|"%s"|\n' % (a, x, z, y, b)
ok, bad = row(), row(b=fake)
falhas = 0
def test(label, esperado, body, docs=None, inside=False, flags=('--autos',)):
    global falhas
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp); a = t / 'autos'; a.mkdir()
        for name, s in (docs or {'decisao.txt': pg(d), 'certidao.txt': pg(p)}).items():
            (a / name).write_text(s, encoding='utf8')
        q = (a if inside else t) / 'quadro.md'
        q.write_text(body, encoding='utf8')
        cmd = [sys.executable, '-X', 'utf8', str(script), str(q)]
        for f in flags:
            cmd += [f, str(a)] if f in ('--autos', '--auto') else [f]
        r = subprocess.run(cmd, capture_output=True, encoding='utf8')
        certo = r.returncode == esperado
        falhas += not certo
        print('%-4s saida %d esperado %d %s' % (label, r.returncode, esperado, 'ok' if certo else 'DIVERGE'))
test('C1', 0, h + ok)                                         # par autentico
test('C2', 1, h + bad)                                        # citacao inventada
test('C3', 1, h)                                              # so cabecalho
test('C4', 0, h + row(b='realizado dentro do prazo. Certifico.'), {'decisao.txt': pg(d), 'certidao.txt': pg(p, 'Certifico.')})  # frase que atravessa a pagina
test('A1', 2, h + bad, inside=True)                           # quadro dentro da pasta dos autos
test('A2', 1, h + row(p, d))                                  # falas trocadas entre documentos
test('A3', 1, h + row(x='2026', y='999'))                     # so numeros como localizadores
test('A4', 1, h + row(y='certidao p. 999'))                   # pagina que nao existe
test('A5', 1, h + row(b=p + '" e "Houve fraude'))             # segunda citacao curta inventada
test('A6', 1, h + ok.strip() + 'extra|\n')                    # sexta coluna
test('A7', 1, bad + ok)                                       # sem cabecalho
test('A8', 1, h + ok + bad.strip('|\n') + '\n')               # linha sem barras externas
test('A9', 2, h + bad, flags=('--auto',))                     # opcao digitada errada
test('A10', 2, h + bad, flags=())                             # sem modo
test('A12', 1, h + row(b='O protocolo foi realizado'), {'decisao.txt': pg(d), 'certidao.txt': pg('O protocolo foi realizador.')})  # fim no meio de palavra
test('A13', 3, h + row(b='Pedido deferido.'), {'decisao.txt': pg(d), 'certidao.txt': pg('Pedido deferido.')})  # citacao verdadeira curta
test('A14', 0, h + row(z=r'Prazo A \| B'))                    # barra escapada
test('A15', 1, h + ok, {'decisao.txt': pg(d), 'a.txt': pg('O protocolo foi realizado'), 'b.txt': pg('dentro do prazo.')})  # frase repartida em arquivos
test('A16', 3, h + ok, {'decisao.txt': d, 'certidao.txt': p}) # arquivos sem marca de pagina
test('A17', 3, h + ok, flags=('--so-estrutura',))             # modo so estrutura
test('A18', 1, h + ok, {'decisao.txt': pg(d), 'certidao.txt': pg('x'), 'minuta.txt': pg(p)})  # trecho so existe em minuta
print('falhas:', falhas)
sys.exit(1 if falhas else 0)

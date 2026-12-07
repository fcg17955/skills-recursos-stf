#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
conferir_quadro_de_prova.py

Confere o quadro que sustenta a afirmacao de que uma decisao judicial declarou
fato que o processo desmente. O quadro e uma tabela Markdown com cinco colunas,
nesta ordem:

  1. O que a decisao declara (frase literal, entre aspas)
  2. Onde a decisao declara (documento e pagina ou evento)
  3. O que o documento do processo registra
  4. Documento do processo e pagina ou evento
  5. Trecho literal do documento do processo (entre aspas)

O programa reprova a linha que nao tiver as cinco celulas, que nao trouxer a
frase literal da decisao e o trecho literal do documento entre aspas, ou que
nao indicar pagina ou evento. Com --autos PASTA, procura cada trecho entre
aspas nos textos extraidos do processo (.txt e .md da pasta e das subpastas) e
reprova o trecho que nao existir la, palavra por palavra.

O programa nao decide se o juiz errou. Ele so impede que entre na peca uma
linha sem prova conferivel. Linha reprovada nao vai a peca.

Uso:
  python conferir_quadro_de_prova.py quadro.md
  python conferir_quadro_de_prova.py quadro.md --autos C:\\caminho\\textos_extraidos

Saida: uma linha por linha do quadro (OK ou REPROVADA, com o motivo) e codigo
de saida 1 se alguma linha for reprovada ou se o quadro estiver vazio.
"""
import os
import re
import sys
import unicodedata

ASPAS = r'["\u201c\u201d\u00ab\u00bb]'
MIN_TRECHO = 20


def norm(s):
    s = unicodedata.normalize("NFKC", s).lower()
    s = s.replace("\u00ad", "")
    s = re.sub(r"-\s*\n\s*", "", s)
    return re.sub(r"\s+", " ", s).strip()


def trechos(celula):
    achados = re.findall(ASPAS + r"(.+?)" + ASPAS, celula, flags=re.S)
    return [t.strip() for t in achados if len(t.strip()) >= MIN_TRECHO]


def linhas_do_quadro(texto):
    out = []
    for n, l in enumerate(texto.splitlines(), 1):
        l = l.strip()
        if not l.startswith("|"):
            continue
        cel = [c.strip() for c in l.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c or "-") for c in cel):
            continue
        out.append((n, cel))
    return out[1:] if out else []


def ler_autos(pasta):
    partes = []
    for raiz, _, arqs in os.walk(pasta):
        for a in arqs:
            if a.lower().endswith((".txt", ".md")):
                try:
                    partes.append(open(os.path.join(raiz, a), encoding="utf-8", errors="replace").read())
                except OSError:
                    pass
    return norm("\n".join(partes))


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    quadro = argv[1]
    autos = None
    if "--autos" in argv:
        i = argv.index("--autos")
        if i + 1 >= len(argv):
            print("ERRO: --autos pede o caminho da pasta dos textos extraidos.")
            return 2
        pasta = argv[i + 1]
        if not os.path.isdir(pasta):
            print("ERRO: pasta dos autos nao encontrada: " + pasta)
            return 2
        autos = ler_autos(pasta)
        if not autos:
            print("ERRO: a pasta dos autos nao tem texto extraido (.txt ou .md).")
            return 2
    linhas = linhas_do_quadro(open(quadro, encoding="utf-8-sig").read())
    if not linhas:
        print("REPROVADO: nenhum quadro encontrado em " + quadro)
        return 1
    reprovadas = 0
    for n, cel in linhas:
        motivos = []
        if len(cel) < 5 or any(not c for c in cel[:5]):
            motivos.append("faltam celulas (sao cinco colunas)")
        else:
            dec, onde_dec, _, onde_doc, lit = cel[:5]
            t_dec, t_doc = trechos(dec), trechos(lit)
            if not t_dec:
                motivos.append("falta a frase literal da decisao entre aspas")
            if not t_doc:
                motivos.append("falta o trecho literal do documento do processo entre aspas")
            if not re.search(r"\d", onde_dec):
                motivos.append("falta a pagina ou o evento da decisao")
            if not re.search(r"\d", onde_doc):
                motivos.append("falta a pagina ou o evento do documento do processo")
            if autos is not None:
                for t in t_dec + t_doc:
                    if norm(t) not in autos:
                        motivos.append('trecho nao encontrado nos autos: "' + t[:60] + '..."')
        if motivos:
            reprovadas += 1
            print("linha %d: REPROVADA: %s" % (n, "; ".join(motivos)))
        else:
            print("linha %d: OK" % n)
    if autos is None:
        print("AVISO: sem --autos, os trechos nao foram procurados no texto do processo; a conferencia ficou pela metade.")
    print("%d linha(s) conferida(s); %d reprovada(s)." % (len(linhas), reprovadas))
    return 1 if reprovadas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

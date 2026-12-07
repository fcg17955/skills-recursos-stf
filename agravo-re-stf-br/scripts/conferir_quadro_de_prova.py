#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
conferir_quadro_de_prova.py

Confere o quadro que sustenta a afirmacao de que uma decisao judicial declarou
fato que o processo desmente. O quadro e uma tabela Markdown com cabecalho,
linha separadora e cinco colunas, nesta ordem:

  1. O que a decisao declara (frase literal, entre aspas)
  2. Onde a decisao declara: nome do arquivo de texto da decisao e pagina
  3. O que o documento do processo registra
  4. Nome do arquivo de texto do documento do processo e pagina
  5. Trecho literal do documento do processo (entre aspas)

Uso:
  python conferir_quadro_de_prova.py quadro.md --autos PASTA
  python conferir_quadro_de_prova.py quadro.md --so-estrutura

PASTA e a pasta que guarda somente os textos extraidos dos autos (.txt ou .md),
um arquivo por documento, com as paginas marcadas por linhas "=== Pagina N ===".
O quadro, as minutas e as notas ficam fora dela: o programa recusa o quadro
que estiver dentro da pasta.

O que o programa faz: procura cada trecho entre aspas somente no arquivo e na
pagina que a propria linha indica (a pagina seguinte entra na busca, porque a
frase pode atravessar a quebra), por palavras inteiras, e mostra o que vem
antes e depois do trecho, para a leitura do contexto. Imprime o SHA-256 de cada
arquivo usado, que fixa a versao conferida.

O que o programa nao faz: nao le sentido. Nao decide se o julgador errou, nao
percebe negacao ou ressalva vizinha ao trecho e nao atesta que o arquivo de
texto corresponde ao documento original. O codigo 0 diz so que cada trecho
esta, palavra por palavra, no lugar indicado.

Codigos de saida:
  0  todas as linhas conferidas no arquivo e na pagina indicados
  1  ha linha reprovada, ou o quadro esta vazio ou malformado
  2  erro de uso ou de leitura (nada foi conferido)
  3  nenhuma linha reprovada, mas a conferencia ficou incompleta (arquivo sem
     marca de pagina, trecho curto, ou modo --so-estrutura): completar a olho
"""
import hashlib
import os
import re
import sys
import unicodedata

ASPAS_ABRE = '"“«'
ASPAS_FECHA = '"”»'
MIN_TRECHO = 20
RE_PAGINA_MARCA = re.compile(r"^=+\s*p[aá]gina\s+(\d+)\s*=+\s*$", re.I | re.M)
RE_PAGINA_CEL = re.compile(r"(?:\bp\.|\bp[aá]g\.|\bp[aá]ginas?\b|\bfls?\.|\bfolhas?\b)\s*(\d+)", re.I)
RE_SEPARADOR = re.compile(r":?-{2,}:?")


def norm(s):
    s = unicodedata.normalize("NFKC", s).lower()
    s = s.replace("­", "")
    s = re.sub(r"-\s*\n\s*", "", s)
    return re.sub(r"\s+", " ", s).strip()


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def celulas(linha):
    partes = re.split(r"(?<!\\)\|", linha.strip())
    if partes and partes[0].strip() == "":
        partes = partes[1:]
    if partes and partes[-1].strip() == "":
        partes = partes[:-1]
    return [p.replace("\\|", "|").strip() for p in partes]


def trechos(celula):
    padrao = "[" + ASPAS_ABRE + "](.+?)[" + ASPAS_FECHA + "]"
    return [t.strip() for t in re.findall(padrao, celula, flags=re.S) if t.strip()]


def ler_quadro(texto):
    """Devolve (linhas, erros). linhas = [(numero, celulas)]."""
    erros, tab = [], []
    for n, l in enumerate(texto.splitlines(), 1):
        s = l.strip()
        if not s:
            continue
        if s.startswith("|"):
            tab.append((n, celulas(s)))
        elif len(re.findall(r"(?<!\\)\|", s)) >= 4:
            erros.append("linha %d: REPROVADA: linha de tabela sem a barra inicial" % n)
    if not tab:
        return [], erros
    if len(tab) < 2 or not all(RE_SEPARADOR.fullmatch(c) for c in tab[1][1]):
        erros.append("linha %d: REPROVADA: o quadro precisa de cabecalho e de linha separadora antes das linhas de prova" % tab[0][0])
        return [], erros
    if len(tab[0][1]) != 5 or any(trechos(c) for c in tab[0][1]):
        erros.append("linha %d: REPROVADA: o cabecalho precisa ter cinco colunas e nenhuma citacao" % tab[0][0])
        return [], erros
    return [x for x in tab[2:] if not all(RE_SEPARADOR.fullmatch(c or "-") for c in x[1])], erros


class Documento(object):
    def __init__(self, caminho):
        bruto = open(caminho, "rb").read()
        self.nome = os.path.basename(caminho)
        self.chave = norm(sem_acento(os.path.splitext(self.nome)[0]))
        self.sha = hashlib.sha256(bruto).hexdigest()
        texto = bruto.decode("utf-8-sig", errors="strict")
        self.paginas = {}
        marcas = list(RE_PAGINA_MARCA.finditer(texto))
        for i, m in enumerate(marcas):
            fim = marcas[i + 1].start() if i + 1 < len(marcas) else len(texto)
            self.paginas[int(m.group(1))] = norm(texto[m.end():fim])
        self.inteiro = norm(RE_PAGINA_MARCA.sub("\n", texto))

    def recorte(self, pagina):
        """Texto da pagina e da seguinte, ou None se a pagina nao existe."""
        if pagina not in self.paginas:
            return None
        return (self.paginas[pagina] + " " + self.paginas.get(pagina + 1, "")).strip()


def achar(trecho, texto):
    """Posicao do trecho em palavras inteiras, ou -1."""
    m = re.search(r"(?<!\w)" + re.escape(norm(trecho)) + r"(?!\w)", texto)
    return m.start() if m else -1


def contexto(texto, pos, tam):
    a, b = max(0, pos - 60), min(len(texto), pos + tam + 60)
    return "..." + texto[a:pos] + "[" + texto[pos:pos + tam] + "]" + texto[pos + tam:b] + "..."


def conferir_lado(rotulo, citacoes, onde, docs, motivos, ressalvas, usados, saida):
    cel = norm(sem_acento(onde))
    cands = sorted([d for d in docs if d.chave and re.search(r"(?<!\w)" + re.escape(d.chave) + r"(?!\w)", cel)], key=lambda d: -len(d.chave))
    if cands:
        doc = cands[0]
    elif len(docs) == 1:
        doc = docs[0]
    else:
        motivos.append("%s: a celula de localizacao nao nomeia arquivo da pasta dos autos" % rotulo)
        return
    usados.add(doc)
    m = RE_PAGINA_CEL.search(onde)
    if doc.paginas:
        if not m:
            motivos.append("%s: falta a pagina (p. N) em %s" % (rotulo, doc.nome))
            return
        texto = doc.recorte(int(m.group(1)))
        if texto is None:
            motivos.append("%s: a pagina %s nao existe em %s" % (rotulo, m.group(1), doc.nome))
            return
        lugar = "%s, p. %s" % (doc.nome, m.group(1))
    else:
        texto = doc.inteiro
        lugar = doc.nome
        ressalvas.append("%s: %s nao tem marca de pagina; pagina nao conferida" % (rotulo, doc.nome))
    for t in citacoes:
        pos = achar(t, texto)
        if pos < 0:
            motivos.append('%s: trecho nao encontrado em %s: "%s"' % (rotulo, lugar, t[:70]))
            continue
        if len(norm(t)) < MIN_TRECHO:
            ressalvas.append('%s: trecho curto, conferir a olho: "%s"' % (rotulo, t))
        saida.append("    %s em %s: %s" % (rotulo, lugar, contexto(texto, pos, len(norm(t)))))


def main(argv):
    args = argv[1:]
    quadro, pasta, so_estrutura = None, None, False
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--autos":
            if i + 1 >= len(args):
                print("ERRO: --autos pede o caminho da pasta dos textos extraidos.")
                return 2
            pasta = args[i + 1]
            i += 2
        elif a == "--so-estrutura":
            so_estrutura = True
            i += 1
        elif a.startswith("-"):
            print("ERRO: opcao desconhecida: " + a)
            return 2
        elif quadro is None:
            quadro = a
            i += 1
        else:
            print("ERRO: argumento a mais: " + a)
            return 2
    if quadro is None or (pasta is None) == (not so_estrutura):
        print(__doc__)
        print("ERRO: informe o quadro e exatamente um modo: --autos PASTA ou --so-estrutura.")
        return 2
    try:
        texto_quadro = open(quadro, encoding="utf-8-sig").read()
    except (OSError, UnicodeError) as e:
        print("ERRO: nao foi possivel ler o quadro: %s" % e)
        return 2
    docs = []
    if pasta is not None:
        if not os.path.isdir(pasta):
            print("ERRO: pasta dos autos nao encontrada: " + pasta)
            return 2
        raiz_autos = os.path.realpath(pasta)
        if os.path.commonpath([raiz_autos, os.path.realpath(quadro)]) == raiz_autos:
            print("ERRO: o quadro esta dentro da pasta dos autos; a pasta guarda somente os textos extraidos do processo.")
            return 2
        for raiz, _, arqs in os.walk(pasta):
            for a in sorted(arqs):
                if a.lower().endswith((".txt", ".md")):
                    try:
                        docs.append(Documento(os.path.join(raiz, a)))
                    except (OSError, UnicodeError) as e:
                        print("ERRO: nao foi possivel ler %s: %s" % (os.path.join(raiz, a), e))
                        return 2
        if not docs:
            print("ERRO: a pasta dos autos nao tem texto extraido (.txt ou .md).")
            return 2
    linhas, erros = ler_quadro(texto_quadro)
    for e in erros:
        print(e)
    if not linhas:
        print("REPROVADO: nenhuma linha de prova encontrada em " + quadro)
        return 1
    reprovadas, incompletas, usados = len(erros), 0, set()
    for n, cel in linhas:
        motivos, ressalvas, saida = [], [], []
        if len(cel) != 5 or any(not c for c in cel):
            motivos.append("a linha precisa de exatamente cinco celulas preenchidas (tem %d)" % len(cel))
        else:
            dec, onde_dec, _, onde_doc, lit = cel
            t_dec, t_doc = trechos(dec), trechos(lit)
            if not t_dec:
                motivos.append("falta a frase literal da decisao entre aspas")
            if not t_doc:
                motivos.append("falta o trecho literal do documento do processo entre aspas")
            if not so_estrutura and t_dec and t_doc:
                conferir_lado("decisao", t_dec, onde_dec, docs, motivos, ressalvas, usados, saida)
                conferir_lado("documento", t_doc, onde_doc, docs, motivos, ressalvas, usados, saida)
            elif so_estrutura:
                for rot, onde in (("decisao", onde_dec), ("documento", onde_doc)):
                    if not RE_PAGINA_CEL.search(onde):
                        motivos.append("%s: falta a pagina (p. N)" % rot)
        if motivos:
            reprovadas += 1
            print("linha %d: REPROVADA: %s" % (n, "; ".join(motivos)))
        elif ressalvas or so_estrutura:
            incompletas += 1
            print("linha %d: INCOMPLETA: %s" % (n, "; ".join(ressalvas) or "citacoes nao procuradas nos autos"))
        else:
            print("linha %d: OK" % n)
        for s in saida:
            print(s)
    for d in sorted(usados, key=lambda d: d.nome):
        print("arquivo conferido: %s sha256 %s" % (d.nome, d.sha))
    print("%d linha(s) de prova; %d reprovada(s); %d incompleta(s)." % (len(linhas), reprovadas, incompletas))
    if reprovadas:
        return 1
    return 3 if incompletas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

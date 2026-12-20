#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Conferência de peça dirigida ao STF (recurso extraordinário e correlatos).

Uso:
  python scripts/conferir_peca_stf.py PECA.md [VERSAO_ANTERIOR.md]
  python scripts/conferir_peca_stf.py --so-precedentes PECA.md

A seção 7 confere cada precedente citado contra references/precedentes-lidos.md,
a lista dos lidos por inteiro, com o uso e o limite de cada um.

Aponta onde reler; não decide. Regras conferidas: skill
recurso-extraordinario-stf-cordioli, § 7 (conferência antes de entregar).
As regras de língua que a seção 1 também aponta (unanimidade, contração com
artigo indefinido) estão em references/regras-de-redacao.md. O programa
acompanha as skills recurso-extraordinario-stf-cordioli e agravo-re-stf-cordioli,
com o mesmo texto nas duas.
"""
import difflib
import io
import os
import re
import sys
import unicodedata

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# 1. Fórmulas vedadas: autolimitação (§ 4.2), confissão de pesquisa (§ 4.3),
#    termos inventados, unanimidade e contração (references/regras-de-redacao.md).
FORMULAS = [
    (r"\bn[ãa]o pede\b", "autolimitação"),
    (r"\bn[ãa]o sustenta\b", "autolimitação"),
    (r"\bn[ãa]o alega\b", "autolimitação"),
    (r"\bn[ãa]o afirma\b", "autolimitação"),
    (r"\bn[ãa]o pretende\b", "autolimitação"),
    (r"pedido pr[óo]prio", "autolimitação"),
    (r"\bpor si s[óo]\b|\bpor si\b", "autolimitação"),
    (r"\bsozinh[oa]s?\b", "autolimitação"),
    (r"apenas como medida", "autolimitação"),
    (r"s[óo] para registrar|apenas para registro", "autolimitação"),
    (r"\bn[ãa]o (?:foi |foram )?lid[oa]s?\b|\bn[ãa]o leu\b", "confissão de pesquisa"),
    (r"\bn[ãa]o (?:foi |foram )?medid[oa]s?\b|\bn[ãa]o mediu\b", "confissão de pesquisa"),
    (r"\bn[ãa]o (?:foi |foram )?pesquisad[oa]s?\b|\bn[ãa]o pesquisou\b", "confissão de pesquisa"),
    (r"\bn[ãa]o localizad[oa]s?\b", "confissão de pesquisa"),
    (r"\bamostra\b", "confissão de pesquisa (amostra)"),
    (r"sortead", "termo inventado"),
    (r"un[âa]nim", "unanimidade: não se noticia; noticia-se o voto vencido"),
    (r"\bnum\b|\bnuma\b|\bnuns\b|\bnumas\b", "contração com artigo indefinido: escreva em um, em uma"),
    (r"Conven[çc][ãa]o Americana", "Convenção Americana: só por ordem do cliente"),
]

RE_CR = re.compile(r"\bCR\b|Constitui[çc][ãa]o", re.I)
RE_CPC = re.compile(r"\bCPC\b|C[óo]digo de Processo Civil", re.I)
RE_STF = re.compile(
    r"\b(?:RE|ARE|AI|MS|Rcl|AO|ADI|ADC|ADPF|HC|RHC|RMS)\s+\d{1,3}(?:\.\d{3})*"
    r"|S[úu]mula(?: Vinculante)? (?:n\.º )?\d+|Tema \d+"
)
RE_DH = re.compile(
    r"Pacto Internacional|PIDCP|Coment[áa]rio Geral|Princ[íi]pios B[áa]sicos|"
    r"direitos humanos|tratado", re.I)
RE_TITULO = re.compile(r"^(#{2,4})\s+(.*)$")
RE_NUM_SEM_PONTO = re.compile(r"^#{2,4}\s+\d+(?:\.\d+)*\s")


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9 ]+", " ", s)


ABREV = ["art", "arts", "inc", "incs", "fl", "fls", "Min", "Des", "Rel", "Res", "p", "pp",
         "cf", "Cf", "al", "n", "ed", "Dr", "Dra", "Sr", "Sra", "Prof", "v", "Ex", "Exa"]
RE_URL = re.compile(r"https?://\S+")


def frases(texto):
    texto = re.sub(r"\[\^[^\]]+\]", "", texto)
    texto = RE_URL.sub("URL", texto)
    for a in ABREV:
        texto = re.sub(r"\b%s\." % a, a + "\u2024", texto)
    partes = re.split(r"(?<=[.;:!?])\s+(?=[A-ZÁÉÍÓÚÂÊÔÃÕÇ\"“(])", texto)
    return [p.strip().replace("\u2024", ".") for p in partes if len(p.strip()) > 40]


def secoes(linhas):
    atual = {"titulo": "(antes do primeiro título)", "nivel": 0, "ini": 1, "linhas": []}
    out = [atual]
    for i, l in enumerate(linhas, 1):
        m = RE_TITULO.match(l)
        if m:
            atual = {"titulo": m.group(2).strip(), "nivel": len(m.group(1)), "ini": i, "linhas": []}
            out.append(atual)
        else:
            atual["linhas"].append((i, l))
    return out


CLASSES = r"Rcl|AREsp|ARE|RE|AI|MS|RMS|REsp|HC|RHC|ADI|ADPF|ADC|Pet|AP|Inq|RO"
RE_CITA = re.compile(r"(?<![A-Za-z])(" + CLASSES + r")\s+(?:n\.?\s?[ºo°]\s*)?(\d{1,3}(?:\.\d{3})+|\d{3,7})")
RE_SUFIXO = re.compile(r"^\s*((?:AgR|EDv|EDcl|ED|QO|RG|MC|AgInt)(?:-(?:AgR|EDv|ED|QO|RG|MC))*)")


def _chave(classe, numero):
    return classe + " " + numero.replace(".", "")


def lista_de_lidos(caminho):
    grupo, itens = "", {}
    for linha in io.open(caminho, encoding="utf-8-sig").read().splitlines():
        if linha.startswith("## "):
            grupo = linha[3:].strip()
        if not linha.startswith("- **"):
            continue
        m = re.search(r"[Ll]imite:\s*(.+)$", linha)
        limite = m.group(1).strip() if m else ""
        for negrito in re.findall(r"\*\*(.+?)\*\*", linha):
            for c in RE_CITA.finditer(negrito):
                suf = RE_SUFIXO.match(negrito[c.end():])
                itens.setdefault(_chave(c.group(1), c.group(2)), []).append(
                    (suf.group(1) if suf else "", grupo, limite))
    return itens


def precedentes(texto):
    print("\n== 7. Precedentes: o que consta e o que não consta da lista dos lidos por inteiro ==")
    lista = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "precedentes-lidos.md")
    if not os.path.exists(lista):
        print("  lista não encontrada: " + lista)
        return 1
    itens = lista_de_lidos(lista)
    vistos = {}
    for c in RE_CITA.finditer(texto):
        suf = RE_SUFIXO.match(texto[c.end():c.end() + 30])
        vistos.setdefault(_chave(c.group(1), c.group(2)), set()).add(suf.group(1) if suf else "")
    fora = 0
    for k in sorted(vistos):
        citado = ", ".join(sorted(s for s in vistos[k] if s)) or "sem sufixo"
        if k not in itens:
            fora += 1
            print(f"  [FORA DA LISTA] {k} ({citado}): ler o inteiro teor antes de citar.")
            continue
        for suf, grupo, limite in itens[k]:
            if grupo.startswith("4.") and suf not in vistos[k]:
                continue
            print(f"  [na lista] {k} {suf} | citado como: {citado}")
            print(f"      grupo: {grupo}")
            if limite:
                print(f"      limite: {limite}")
            if grupo.startswith("4."):
                print("      ATENÇÃO: a lista manda não citar este julgamento.")
                fora += 1
    print(f"  {len(vistos)} precedente(s) citado(s); {fora} a reler.")
    return fora


def main():
    if "--so-precedentes" in sys.argv:
        args = [a for a in sys.argv[1:] if a != "--so-precedentes"]
        if not args:
            print(__doc__)
            return 2
        n = sum(precedentes(open(a, encoding="utf-8").read()) for a in args)
        print(f"\nPontos a reler: {n}. O script aponta; quem decide é a leitura.")
        return 0
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    texto = open(sys.argv[1], encoding="utf-8").read()
    linhas = texto.splitlines()
    sec = secoes(linhas)
    aviso = 0

    print("== 1. Fórmulas vedadas (autolimitação, confissão, termo inventado) ==")
    for i, l in enumerate(linhas, 1):
        l = RE_URL.sub("[endereço]", l)
        for rx, rot in FORMULAS:
            for m in re.finditer(rx, l, re.I):
                a, b = max(0, m.start() - 60), min(len(l), m.end() + 60)
                print(f"  l. {i} [{rot}]: ...{l[a:b]}...")
                aviso += 1

    print("\n== 2. Títulos: dispositivo da CR, precedente do STF na abertura, CR x CPC ==")
    for s in sec[1:]:
        corpo = "\n".join(t for _, t in s["linhas"])
        abertura = "\n".join([p for p in corpo.split("\n\n") if p.strip()][:2])
        ncr, ncpc = len(RE_CR.findall(corpo)), len(RE_CPC.findall(corpo))
        marcas = []
        if not RE_CR.search(s["titulo"]):
            marcas.append("título sem CR")
        if s["nivel"] >= 3 and not RE_STF.search(abertura):
            marcas.append("abertura sem precedente do STF")
        if ncpc > ncr:
            marcas.append(f"CPC ({ncpc}) > CR ({ncr})")
        flag = "  <-- " + "; ".join(marcas) if marcas else ""
        print(f"  l. {s['ini']} {'#' * s['nivel']} {s['titulo'][:110]}{flag}")
        if RE_NUM_SEM_PONTO.match(linhas[s["ini"] - 1]):
            print(f"     l. {s['ini']}: número da capitulação sem ponto")
            aviso += 1

    print("\n== 3. Repetição: trechos de 12 palavras ou mais que voltam em outra seção ==")
    palavras_sec = []
    ocorr = {}
    for idx, s in enumerate(sec):
        pal = norm(" ".join(t for _, t in s["linhas"] if not t.startswith("|"))).split()
        palavras_sec.append(pal)
        for k in range(len(pal) - 11):
            ocorr.setdefault(" ".join(pal[k:k + 12]), []).append((idx, k))
    grupos = {}
    for g, occ in ocorr.items():
        secs = tuple(sorted({i for i, _ in occ}))
        if len(secs) < 2:
            continue
        i0, k0 = min(occ)
        grupos.setdefault(secs, []).append((i0, k0))
    trechos = []
    for secs, posicoes in grupos.items():
        posicoes.sort()
        ini = fim = None
        for i0, k0 in posicoes + [(None, None)]:
            if ini is not None and i0 == ini[0] and k0 <= fim + 1:
                fim = k0
                continue
            if ini is not None:
                pal = palavras_sec[ini[0]]
                trechos.append((fim - ini[1] + 12, " ".join(pal[ini[1]:fim + 12]), secs))
            if i0 is not None:
                ini, fim = (i0, k0), k0
    trechos.sort(key=lambda t: -t[0])
    for n_pal, txt, secs in trechos[:30]:
        tit = "; ".join(sec[i]["titulo"][:40] for i in secs)
        print(f"  {n_pal} palavras, {len(secs)} seções ({tit}): \"{txt[:200]}\"")
        aviso += 1
    if len(trechos) > 30:
        print(f"  (mais {len(trechos) - 30} trechos repetidos não listados)")

    print("\n== 4. Direitos humanos ==")
    cita = RE_DH.search(texto)
    capitulo = any(re.search(r"direitos humanos", s["titulo"], re.I) for s in sec)
    if cita and not capitulo:
        print("  A peça cita tratado ou direitos humanos e não tem capítulo com 'direitos humanos' no título.")
        aviso += 1
    else:
        print("  ok" if capitulo else "  a peça não cita tratado nem direitos humanos")

    print("\n== 5. Quadros ==")
    for s in sec:
        uteis = [(i, t) for i, t in s["linhas"] if t.strip()]
        if uteis and uteis[-1][1].lstrip().startswith("|"):
            print(f"  l. {uteis[-1][0]}: seção '{s['titulo'][:60]}' termina em quadro")
            aviso += 1
        for i, t in s["linhas"]:
            if re.match(r"^\s*\*?Fonte\b", t):
                print(f"  l. {i}: linha de fonte depois de quadro")
                aviso += 1

    if len(sys.argv) > 2:
        print("\n== 6. Trechos da versão anterior que não estão na nova (cada um exige ordem literal) ==")
        ant = frases(open(sys.argv[2], encoding="utf-8").read())
        nov = frases(texto)
        nov_n = [norm(f) for f in nov]
        nov_set = set(nov_n)
        for f in ant:
            fn = norm(f)
            if fn in nov_set:
                continue
            if difflib.get_close_matches(fn, nov_n, n=1, cutoff=0.85):
                continue
            print(f"  - {f[:220]}")
            aviso += 1

    aviso += precedentes(texto)

    print(f"\nPontos a reler: {aviso}. O script aponta; quem decide é a leitura.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

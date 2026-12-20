<!-- Arquivo de consulta da skill agravo-re-stf-cordioli. Ler quando o SKILL.md mandar. -->

# Como ler os PDFs dos autos

## 1. Como ler os PDFs dos autos

Os PDFs que representam os autos, em sua maioria, chegam de dois lugares distintos, com ferramentas diferentes:

**Caso A — Usuário carregou o PDF no Claude** (aparece em `/mnt/user-data/uploads/`)

Use `bash_tool` com `python3` diretamente no container. Não use ferramentas de visualização de PDF, não use o Desktop Commander — eles não aceitam caminhos `/mnt/user-data/uploads/`.

Verifique primeiro se PyMuPDF está disponível no container:
```bash
python3 -c "import fitz; print('OK')"
```

Se devolver `OK`, extraia com:
```bash
python3 -c "
import fitz, os
pdf = '/mnt/user-data/uploads/arquivo.pdf'
os.makedirs('/tmp/autos_caso', exist_ok=True)
saida = '/tmp/autos_caso/' + os.path.splitext(os.path.basename(pdf))[0] + '.txt'
doc = fitz.open(pdf); vazias = []
with open(saida, 'w', encoding='utf-8', errors='replace') as f:
    for i, page in enumerate(doc):
        t = page.get_text()
        if len(t.strip()) < 20: vazias.append(i + 1)
        f.write(f'=== Página {i+1} ===\n' + t + '\n')
print(f'{len(doc)} páginas em {saida}; páginas sem texto: {vazias}')
"
```

Cada PDF gera um arquivo de texto próprio, em uma pasta só do caso, que guarda apenas os textos extraídos: quadro, minuta e nota ficam fora dela, porque o conferidor do quadro de prova lê essa pasta como os autos. As páginas que o comando lista como sem texto se rasterizam e se lêem na imagem antes de qualquer conclusão.

Se PyMuPDF não estiver disponível, instale-o:
```bash
pip install pymupdf --break-system-packages -q
```

Busca por termo após extração:
```bash
grep -n "Súmula\|inadmitido\|Evento 133\|não admitido" /tmp/autos_caso/*.txt | head -40
```

Rasterização de página com texto ilegível:
```bash
python3 -c "
import fitz
doc = fitz.open('/mnt/user-data/uploads/arquivo.pdf')
page = doc[NUMERO_DA_PAGINA - 1]
pix = page.get_pixmap(dpi=150)
pix.save('/tmp/pagina.png')
"
```
Depois leia `/tmp/pagina.png` visualmente com a ferramenta `view`.

**Caso B — PDF já está no Windows** (caminho como `C:\...`)

Use o Desktop Commander com PyMuPDF local. Primeiro detecte o Python disponível:

```powershell
foreach ($py in @("python","$env:LOCALAPPDATA\Python\pythoncore-3.14-64\python.exe","$env:LOCALAPPDATA\Programs\Python\Python312\python.exe")) {
    if ((& $py -c "import fitz; print('OK')" 2>$null) -eq 'OK') { Write-Host "Usar: $py"; break }
}
```

Depois use o caminho devolvido no lugar de `[PYTHON]` nos comandos da Seção 1 Caso A, substituindo os caminhos `/mnt/...` pelos caminhos Windows do arquivo. Se o comando de extração escrever texto via redirecionamento do PowerShell (`>`, `*>`) para um arquivo que depois será relido como texto, o arquivo sai em UTF-16LE e aparece com caracteres espaçados/ilegíveis — prefira sempre gravar diretamente do próprio script Python com `io.open(path, "w", encoding="utf-8")`, nunca via redirecionamento de shell.

**Fluxo recomendado em ambos os casos:** extraia o texto completo para arquivo, depois busque por termo para localizar as seções relevantes. Quando o texto de uma página for ilegível, rasterize essa página e leia-a visualmente antes de tirar qualquer conclusão sobre ela. Nunca peça ao usuário para confirmar o conteúdo de uma decisão que você ainda não leu.

---

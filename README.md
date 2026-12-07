# Skills de recurso aos tribunais superiores: recurso extraordinário e agravo em recurso extraordinário

Este repositório reúne duas skills, isto é, pastas de instruções que um assistente de inteligência artificial lê antes de executar uma tarefa, escritas por Fernando Cordioli Garcia para o trabalho com recursos ao Supremo Tribunal Federal — STF. Cada pasta tem um arquivo `SKILL.md` na raiz, que o Claude e os assistentes que adotam o mesmo formato lêem como instrução.

## Aviso

As duas skills pressupõem a leitura integral dos autos, antes de qualquer diagnóstico ou linha da peça, e a conferência da peça por advogado regularmente inscrito na Ordem dos Advogados do Brasil — OAB antes do protocolo. Elas orientam o método de trabalho e não substituem o advogado, não garantem resultado e não dispensam conferir, na fonte oficial e na data do uso, cada lei, súmula, tema e precedente que citam, porque o texto e a jurisprudência mudam depois da última leitura registrada nelas.

## O que cada pasta contém

A pasta `recurso-extraordinario-stf-cordioli` rege a interposição e as razões do recurso extraordinário (art. 102, III, da Constituição da República), as contra-razões e o memorial ao Relator: a ordem de trabalho antes da primeira linha, a estrutura da peça, o capítulo de direitos humanos ligado ao art. 14 do Pacto Internacional sobre Direitos Civis e Políticos, o texto das súmulas e dos temas que barram o recurso, lido na fonte, o caminho do recurso na origem e no STF, e a seção sobre a decisão que declara, como motivo para não julgar o mérito, fato que o processo não contém. Ela traz o arquivo `references/discurso-juridico.md` e o programa `scripts/conferir_quadro_de_prova.py`.

A pasta `agravo-re-stf-br` rege o agravo do art. 1.042 do Código de Processo Civil — CPC contra a inadmissão do recurso extraordinário e o agravo interno do art. 1.030, § 2º, do CPC, cabível quando a inadmissão aplica tema de repercussão geral: a leitura dos autos, a escolha do recurso que cabe contra cada fundamento, a fórmula de afastamento de cada súmula defensiva do STF, o mérito, a consulta ao andamento no STF, o catálogo das fontes de terceiros e a mesma seção sobre a decisão que declara o que impede o julgamento do mérito, com o mesmo programa.

O programa `conferir_quadro_de_prova.py` confere o quadro em que a peça confronta a frase da decisão com o trecho do documento do processo. Ele reprova a linha sem as cinco colunas, sem aspas ou sem página e, quando recebe a pasta dos textos extraídos dos autos, a linha cujo trecho não está, palavra por palavra, no processo. O programa não decide se o julgador errou; só impede que entre na peça uma afirmação sem prova conferível. Requer Python 3, sem outra biblioteca:

```
python scripts/conferir_quadro_de_prova.py quadro.md --autos pasta_dos_textos_extraidos
```

## Como instalar

Cada pasta é uma skill completa, e as duas se completam, de modo que se instalam juntas. No aplicativo do Claude, compacta-se cada pasta em arquivo `.zip`, com o `SKILL.md` dentro da pasta, e envia-se o arquivo na área de skills da conta; no Claude Code, copia-se cada pasta para `~/.claude/skills/`.

## Datas e ortografia

Os textos de lei, súmula, tema e precedente foram lidos na fonte oficial nas datas que cada arquivo registra, a última em 07/12/2026. A ortografia é a anterior ao Acordo Ortográfico de 1990 (idéia, seqüência, vôo), escolha do autor.

## Licença e crédito

Copyright (c) 2026 Fernando Cordioli Garcia. Os arquivos deste repositório estão sob a licença Creative Commons Atribuição 4.0 Internacional (CC BY 4.0), cujo texto integral está no arquivo `LICENSE`. Qualquer pessoa pode copiar, distribuir e adaptar o material, inclusive para fim comercial, desde que dê o crédito ao autor, indique a licença e diga se fez alterações. Forma de crédito: "Fernando Cordioli Garcia, skills recurso-extraordinario-stf-cordioli e agravo-re-stf-br, licença CC BY 4.0", seguida do endereço deste repositório.

## Créditos de terceiros

A skill `agravo-re-stf-br` aproveitou, reescritas e conferidas, a lista de erros que custam a inadmissão e as formalidades do recurso extraordinário da skill "recurso-extraordinario" da coleção LegalSkillsBR, de Gabriel Ramos (https://github.com/prof-ramos/skills), publicada sob a licença MIT, cujo aviso se reproduz abaixo, como essa licença exige. O catálogo `agravo-re-stf-br/references/fontes-abertas-re.md` lista as demais fontes, com autor, licença e endereço: o livro de Maíra Fronza, sob a licença Creative Commons BY-NC 4.0, citado e não reproduzido; o texto didático da Escola Superior do Ministério Público da União; duas dissertações da Universidade de São Paulo; e publicações oficiais do STF, que não têm direito autoral (Lei n.º 9.610/1998, art. 8º, IV).

```
MIT License

Copyright (c) 2026 Gabriel Ramos

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

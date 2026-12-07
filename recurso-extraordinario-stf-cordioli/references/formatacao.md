# Formatação e geração do arquivo da peça

## 6. Formatação e geração do arquivo

**Quando se aplica:** ao gerar o `.docx` e o PDF da peça. A peça fica em Markdown até a ordem expressa de gerar o arquivo.

**Regra-mãe:** a formatação segue a ABNT adaptada ao foro: Garamond 13 no corpo e 12 na citação longa, recuada e em entrelinha simples; capitulação pela NBR 6024, com ponto depois do número; quadros e tabelas pela NBR 14724; páginas numeradas. Esta seção só acrescenta o que é próprio do RE.

**Ação exigida:**

1. **Um só arquivo-fonte.** A interposição e as razões ficam no mesmo `.md`, de nome fixo, separadas por uma linha `---`, que vira quebra de página. Cada parte tem o seu fecho, a sua data e as suas assinaturas.
2. **Gerador.** A peça em papel timbrado do advogado, com notas de rodapé reais, sai de programa que converta o Markdown em `.docx` e aplique o item 3; o gerador não acompanha esta skill. Sem papel timbrado, saem a fonte e o corpo da regra-mãe (Garamond 13, citação longa 12); o papel timbrado que pedir outra fonte a recebe.
3. **O que o gerador aplica.** Entrelinha de 1,5 em todo o corpo, inclusive na interposição, e simples na citação longa, no quadro e na nota; títulos presos ao parágrafo seguinte; último parágrafo, fecho, data e assinaturas presos uns aos outros, para que nenhuma assinatura fique sozinha na página; cabeçalho do quadro repetido na página seguinte; notas de rodapé justificadas.
4. **PDF e conferência visual.** Converter o `.docx` em PDF pelo LibreOffice ou pelo próprio Word e olhar a página da interposição, a página de cada fecho e cada quadro. Assinatura isolada, entrelinha desigual ou quadro cortado se corrigem no `.md` ou no gerador, e gera-se de novo.
5. **Entrega.** Só o `.docx` e o PDF recebem número (`_v01`, `_v02`), em arquivo novo ao lado do anterior, com número que nunca regride nem se reaproveita. O `.md` mantém o nome fixo.

Motivo: a assinatura isolada em página própria é defeito que só a conferência visual apanha.

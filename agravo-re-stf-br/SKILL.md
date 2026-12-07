---
name: agravo-re-stf-br
description: "Redigir e revisar Agravo em Recurso Extraordinário (ARE, art. 1.042 CPC) contra inadmissão de RE por qualquer tribunal (TJ, TRF, TRT, TRE, STJ, TST, TSE, turmas recursais). Acionar em: ARE, negativa de seguimento de RE, jurisprudência defensiva do STF, Temas 660/339, art. 1.030 CPC, agravo interno do art. 1.030, § 2º, decisão de inadmissão mista, repercussão geral, prequestionamento, estratégia recursal constitucional, consulta de andamento/peças de ARE ou Reclamação já em trâmite no STF."
---

# Agravo em Recurso Extraordinário — Método de Trabalho

> **Aviso.** Esta skill pressupõe a leitura integral dos autos, antes de qualquer diagnóstico ou linha da peça, e a conferência da peça por advogado regularmente inscrito na Ordem dos Advogados do Brasil — OAB antes do protocolo. Ela orienta o método de trabalho e não substitui o advogado, não garante resultado e não dispensa conferir, na fonte oficial e na data do uso, cada lei, súmula, tema e precedente que cita, porque o texto e a jurisprudência mudam depois da última leitura registrada aqui.

Autor: Fernando Cordioli Garcia; licença Creative Commons Atribuição 4.0 Internacional (arquivo LICENSE do repositório). A ortografia dos arquivos é a anterior ao Acordo Ortográfico de 1990 (idéia, seqüência, vôo); a peça pode seguir a ortografia que o signatário adotar.

> **Navegador.** Página com desafio anti-robô (Cloudflare Turnstile, hCaptcha ou reCAPTCHA), como o portal do STF, o eproc, o PJe, o DJe e o gov.br, abre-se em navegador comum, com a sessão do usuário. Leitor automático de páginas costuma ser recusado, e o navegador embutido de alguns aplicativos de assistente caiu ao carregar página que sonda WebGL (relato público: issue `anthropics/claude-code#80444`).

**Recurso extraordinário:** a interposição e as razões do RE, as contra-razões e o memorial ao Relator seguem a skill `recurso-extraordinario-stf-cordioli`, publicada no mesmo repositório; esta skill rege o agravo contra a inadmissão.

Aplica-se ao ARE contra inadmissão de RE proveniente de qualquer tribunal: TJ, TRF,
TRT, TRE, STJ, TST, TSE ou turma recursal (JEF ou JEC). A peça resolve dois
problemas sequenciais: (1) vencer a barreira da admissibilidade defensiva; (2)
demonstrar a violação constitucional de fundo. Nenhum pode ser sacrificado ao outro.

**Regra de ordem absoluta:** se o usuário trouxer PDFs dos autos, execute a Seção 1 antes de qualquer outra ação — antes de perguntar o escopo, antes de responder. Se os autos forem carregados no Claude, extraia no container (Caso A); se o PDF está no Windows do usuário, use o Desktop Commander (Caso B). Leia os autos integralmente antes de qualquer diagnóstico ou argumento. Só após a leitura, e a transcrição dos audiovisuais de depoimentos, interrogatórios, e demais provas, completa e integralmente, passe à Seção 2. Em nenhum caso peça ao usuário para rodar scripts manualmente ou mover arquivos.

---


## Hermenêutica: Carlos Maximiliano

Ao arguir o **sentido ou o alcance** de um dispositivo nesta matéria, a base é a exegese
clássica de Carlos Maximiliano, *Hermenêutica e Aplicação do Direito*, 20. ed. **Foco aqui:** interpretação constitucional (§§ 358–381): leitura ampla e finalística, que dê eficácia à norma. Aplicar ao prequestionamento a substância da violação, sem prejuízo da fórmula literal do dispositivo nos embargos e da violação direta, não reflexa. A exegese fica no sentido possível do texto (interpretação × construção, §§ 45–47); o capítulo constitucional de Maximiliano é raiz histórica, não estado da arte.

**Como citar — nunca autor-data.** A doutrina de Maximiliano entra pela forma de citação
própria desta skill (nota de rodapé para a doutrina, no padrão da peça recursal), jamais em autor-data. Referência completa, quando cabível:
MAXIMILIANO, Carlos. *Hermenêutica e aplicação do direito*. 20. ed. Rio de Janeiro: Forense,
2011 — sempre com o § (número marginal). **Citação direta só com o exemplar da obra à
vista**; sem ele, paráfrase com *Cf.* e o §, nunca aspas. Em divergência de **forma**,
prevalece esta skill; de **conteúdo doutrinário**, o texto de Maximiliano.

## 1. Como ler os PDFs dos autos

O procedimento de extração e catalogação (PyMuPDF, ordem de leitura, o que registrar de
cada peça) está em **`references/leitura-dos-autos.md`**. É a primeira ação de todo
trabalho em ARE — os autos são o único canônico.
## 2. Pré-leitura obrigatória — antes de escrever uma linha

Leia os autos integralmente antes de qualquer diagnóstico. Buscas por termo pressupõem que você já saberia o que procurar — e isso seria um prejulgamento (daí o porquê de primeiro ler tudo, os autos todos, trascrever seus audiovisuais). Só após a leitura completa passe aos subtítulos abaixo.

Para leitura por partes quando os autos forem muito extensos, extraia e leia por intervalos de páginas:

```bash
python3 -c "
import fitz
doc = fitz.open('/mnt/user-data/uploads/arquivo.pdf')
ini, fim = PAGINA_INICIO - 1, PAGINA_FIM
for i in range(ini, min(fim, len(doc))):
    print(f'=== Página {i+1} ===')
    print(doc[i].get_text())
"
```

Quando o texto de uma página vier ilegível, rasterize-a e leia visualmente com `view` antes de continuar; o comando de rasterização está em `references/leitura-dos-autos.md`.

**2.1 Identificar o fundamento da inadmissão e o recurso que cabe contra cada um**

O recurso não se escolhe pelo nome da súmula ou do tema que a decisão cita, e sim pelo inciso do art. 1.030 do CPC em que a presidência ou a vice-presidência da origem se apoiou para cada fundamento. Cada fundamento recebe o recurso que a lei lhe dá:

| Fundamento da decisão da origem | Base legal | Recurso cabível |
|---|---|---|
| Requisito geral de admissibilidade: súmula clássica (279, 280, 282, 283, 284, 356, 636 e outras), intempestividade, preparo, falta de tópico de repercussão geral | Art. 1.030, V | Agravo em recurso extraordinário (art. 1.042), dirigido ao presidente ou ao vice-presidente da origem e julgado pelo Supremo; impugna cada fundamento (§ 6) |
| Tema de repercussão geral sem repercussão reconhecida, ou acórdão conforme tese fixada em repercussão geral, inclusive os Temas 181, 339 e 660 | Art. 1.030, I, "a" | Agravo interno ao colegiado do próprio tribunal de origem (art. 1.030, § 2º, e art. 1.021); o distinguishing do tema faz-se nele (`references/sumulas-defensivas-stf.md`, Grupo F) |
| Acórdão conforme tese de recursos repetitivos | Art. 1.030, I, "b" | Agravo interno na origem (art. 1.030, § 2º) |
| Sobrestamento à espera do julgamento de tema | Art. 1.030, III | Agravo interno na origem (art. 1.030, § 2º) |
| Decisão mista: tema de repercussão geral e fundamento autônomo do inciso V | Art. 1.030, I, "a", e V | Os dois recursos, no mesmo prazo, cada um contra a parte da decisão que lhe toca |

Texto da lei, lido no Planalto em 07/12/2026 (https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13105.htm): "Da decisão proferida com fundamento nos incisos I e III caberá agravo interno, nos termos do art. 1.021" (art. 1.030, § 2º); e o art. 1.042, na redação da Lei n.º 15.484/2026, dá o agravo contra a inadmissão "salvo quando fundada na aplicação de entendimento firmado em regimes de repercussão geral, de relevância da questão de direito federal infraconstitucional ou de julgamento de recursos repetitivos" (https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15484.htm).

O que o Supremo decide sobre a escolha, em ementas oficiais lidas em 07/12/2026 na pesquisa de jurisprudência do Tribunal (https://jurisprudencia.stf.jus.br):

- O agravo em recurso extraordinário contra a parte da decisão que aplica tema de repercussão geral é erro grosseiro e não admite fungibilidade: Rcl 96.417 ED-AgR (Primeira Turma, Relator o Ministro Flávio Dino, julgamento em 28/09/2026); ARE 1.570.471 AgR-segundo (Segunda Turma, Relator o Ministro Gilmar Mendes, 28/09/2026); Rcl 90.423 AgR (Segunda Turma, Relator o Ministro André Mendonça, 22/04/2026).
- A inadmissão pelos Temas 181, 339 e 660 é aplicação de repercussão geral e desafia agravo interno: Rcl 99.545 AgR (Segunda Turma, Relator o Ministro Gilmar Mendes, 26/10/2026); quanto ao Tema 660, também a Rcl 86.996 AgR (Segunda Turma, Relator o Ministro Gilmar Mendes, 16/06/2026); quanto aos Temas 181 e 339 aplicados juntos, a Rcl 74.882 AgR-ED (Segunda Turma, Relator o Ministro Gilmar Mendes, 25/04/2025).
- A decisão mista exige os dois agravos, em exceção ao princípio da unirrecorribilidade, e o agravo em recurso extraordinário sozinho é erro grosseiro: Rcl 80.679 AgR (Primeira Turma, Relator o Ministro Flávio Dino, 06/10/2025, vencido o Ministro Alexandre de Moraes).
- A alegação de que o recurso extraordinário trazia tese que o tema aplicado não alcança vai no agravo interno e não justifica o agravo em recurso extraordinário: Rcl 90.423 AgR.
- O recurso incabível não impede o trânsito em julgado, e a conversão posterior, pela origem, do agravo em recurso extraordinário em agravo interno não o desfaz: Rcl 80.993 AgR (Primeira Turma, Relator o Ministro Flávio Dino, 24/11/2026).
- A reclamação ao Supremo contra a aplicação do tema exige o agravo interno julgado antes (art. 988, § 5º, II, do CPC): Rcl 99.545 AgR. Desde a Lei n.º 15.484/2026, a reclamação "será liminarmente indeferida" quando não esgotadas as instâncias ordinárias "ou o ato atacado não se mostrar manifestamente em desacordo com o precedente qualificado" (texto lido no Planalto em 07/12/2026).

**Ação exigida:** antes da primeira linha, listar cada fundamento da decisão de inadmissão com o inciso do art. 1.030 em que se apóia. Havendo tema de repercussão geral entre eles, redigir também o agravo interno, no mesmo prazo de quinze dias úteis, dirigido ao órgão que o regimento da origem indicar, com o distinguishing do Grupo F. O erro na escolha não se corrige depois.

**2.2 Ler a decisão de inadmissão**

- Quais súmulas e/ou Temas foram invocados e em quais parágrafos.
- A qual argumento da parte cada um foi aplicado.
- Se a inadmissão foi total ou parcial — fundamentos autônomos exigem tratamento separado.
- Se há questão prejudicial não apreciada: gratuidade, tempestividade, preparo, repercussão geral.

**2.3 Ler o acórdão recorrido — separar três camadas**

- Fato incontroverso: o que foi decidido sem disputar o fato em si.
- Qualificação jurídica do fato: campo do direito, portanto campo do RE.
- Afirmação que contradiz documento nos autos: vício de fundamentação, não reexame de fato.

**2.4 Verificar o prequestionamento**

- Quais dispositivos constitucionais foram invocados expressamente nos embargos de declaração.
- A fórmula foi explícita (literal) ou implícita? Se implícita, há risco — o STF não admite prequestionamento implícito.
- Se o prequestionamento for deficiente, trate-o antes de qualquer outro argumento: demonstre que os embargos foram opostos com invocação expressa dos dispositivos constitucionais e invoque o art. 1.025 do CPC/2015, que considera prequestionada a matéria quando os embargos foram opostos ainda que o tribunal permaneça omisso.

**2.5 Inventariar os documentos nos autos**

Regra absoluta: **só entra na peça o que está nos autos ou em ato público oficial**. O que não tem documento fica fora — no arquivo de investigação ou reservado para a via internacional.

---

## 3. O que entra na peça — filtro obrigatório antes de cada parágrafo

Antes de escrever qualquer afirmação fática, classifique o que você sabe sobre aquele fato:

| Status epistêmico | Definição | Conduta |
|---|---|---|
| **Provado nos autos** | Documento indexado, com referência ao Evento/folha | Afirme; cite o documento |
| **Fato em ato público oficial** | Acórdão publicado, diário oficial, sítio oficial | Afirme; indique a fonte |
| **Prova bloqueada** | Requerida e indeferida nos autos | Mencione como cerceamento; não afirme como fato provado |
| **A confirmar** | Hipótese sem documento | Fora da peça |

Este filtro é interno — nunca aparece na peça.

---

## 4. O que perguntar ao usuário antes de começar

Se o usuário não forneceu, pergunte tudo de uma vez — não em turnos:

1. Número do processo e **qual tribunal de origem** (TJ, TRF, TRT, TRE, STJ, TST, TSE, turma recursal JEF/JEC).
2. Fundamentos exatos da inadmissão — súmulas invocadas, Temas de repercussão geral, artigos do CPC — e o inciso do art. 1.030 em que a decisão se apoiou para cada um, que decide entre agravo interno e agravo em recurso extraordinário (§ 2.1).
3. Causas de pedir autônomas do processo principal — cada causa gera tese constitucional separada.
4. Estado do prequestionamento: os embargos de declaração invocaram os dispositivos constitucionais com fórmula literal?
5. Há pedido de gratuidade da justiça pendente de apreciação?
6. Qual o prazo fatal de protocolo?
7. Há via internacional em paralelo? (A resposta define se a seção de convencionalidade é desenvolvida ou apenas registrada.)

---

## 5. Estrutura padrão da peça

```
PARTE 1 — Petição de Interposição
  Endereçada ao Presidente do tribunal de origem (TJ/TRF/TRT/TRE/STJ/TST/TSE)
  ou ao Presidente da Turma Recursal do JEF ou do JEC.
  Conteúdo mínimo: identificação das partes, fundamento (art. 1.042 CPC),
  pedidos de recebimento, eventual retratação (art. 1.042, §4º) e remessa ao STF.

PARTE 2 — Razões do Agravo (endereçadas ao STF)
  § 1. Tempestividade e cabimento
  § 2. Gratuidade da justiça — questão prejudicial (se pendente)
  § 3. Impugnação da inadmissão
       3.1 Uma subseção por fundamento da inadmissão, na ordem em que aparecem
       3.2 Tema de repercussão geral aplicado pela origem: não se impugna aqui;
           vai no agravo interno do art. 1.030, § 2º, interposto no mesmo prazo (§ 2.1)
  § 4. Repercussão geral
  §§ 5+. Mérito — uma seção por tese constitucional autônoma
  § penúltima. Convencionalidade (reforço hermenêutico + registro de esgotamento)
  § última. Prequestionamento
  Pedidos / Rol de anexos
```

**Regra de endereçamento:** a Petição de Interposição vai ao presidente do tribunal de origem; as Razões vão ao STF. Cruzar os endereçamentos é irregularidade formal.

**Turma Recursal JEF/JEC:** o cabimento é incontroverso — a turma recursal é o último grau para fins do art. 102, III, da CR (Súmula 640/STF).

---


## 6. Súmulas defensivas do STF — o coração da peça

O tratamento de cada súmula e obstáculo (279, 280, 282, 283, 284, 356, 636; Temas 660 e
339; prequestionamento; repercussão geral) está em
**`references/sumulas-defensivas-stf.md`**, com a fórmula de afastamento de cada uma.
Abrir SEMPRE ao redigir: a peça de ARE vive ou morre nesse enfrentamento, e afastar
súmula por fórmula genérica é o erro que mais custa inadmissão.

## 7 a 12. Mérito, prejudiciais, redação e lista de revisão

Estrutura de cada seção de mérito constitucional, gratuidade da justiça como questão
prejudicial, registro de esgotamento para fins de convencionalidade, princípios de
redação, proibições absolutas e a lista de revisão final:
**`references/merito-e-redacao.md`**. A lista de revisão é obrigatória antes do
protocolo.

## 13. Consultar andamento e peças no STF

Rota verificada de consulta processual no STF: **`references/consultar-stf.md`**.
Observar a regra de navegador do começo desta skill: o portal do STF abre-se em navegador
comum, nunca por leitor automático de páginas.
## 14. Discurso jurídico: oração, conjugação e posição da parte

Oração com a informação de que o leitor precisa, repertório das orações, tempo, modo e pessoa, voz e responsabilidade, atribuição da versão estatal, posição da parte, contradição no período, hipótese como instrumento de ataque, ordem e repetição, conclusão do ataque, referência sem ambigüidade e léxico jurídico traduzido, com *O Profeta* como modelo e o anexo de recursos: **`references/discurso-juridico.md`**. Ler antes de redigir a peça; o passe de revisão do § 14.14 vai somado à lista de revisão do § 12 de `references/merito-e-redacao.md`.

## 15. Fontes abertas e crédito

O que esta skill aproveitou de terceiros, com autor, licença, endereço e o que cada fonte acrescenta ao método, está em **`references/fontes-abertas-re.md`**: a skill "recurso-extraordinario" da coleção LegalSkillsBR (Gabriel Ramos, repositório prof-ramos/skills, licença MIT, Copyright (c) 2026 Gabriel Ramos), o texto didático da ESMPU sobre recurso especial e extraordinário, o livro *Anotações sobre recursos cíveis* de Maíra Fronza (CC BY-NC 4.0), o Regimento Interno, a bibliografia "Repercussão geral 15 anos" e o Boletim de Repercussão Geral do STF, e duas dissertações da USP (Freitas, 2017, sobre ofensa reflexa; Braz de Oliveira, 2009, sobre repercussão geral). O autor guardou os exemplares com a assinatura SHA-256 de cada arquivo, listada lá, e os endereços de origem permitem baixá-los de novo. Abrir esse arquivo antes de redigir o RE ou o ARE, pela lista de formalidades e de erros que custam a inadmissão (§ 3.1 e § 3.2 de lá), que se soma à lista de revisão do § 12. O crédito dessas fontes não fica nesta skill: vai na peça, no ponto de uso, pelas formas prontas do § 4 de lá, conforme a seção "Fontes, crédito e tendência" ao fim deste SKILL.md.

## 16. Decisão que declara o que impede o julgamento do mérito: só se aponta com prova

**Por quê.** A decisão que não julga o pedido costuma apoiar-se em uma frase sobre o próprio processo (um prazo, uma intimação, a falta de um documento, a falta de um argumento), e essa frase pode não corresponder ao que o processo contém; quando isso acontece, a parte perde o acesso à justiça, e a decisão deixa sem resposta os argumentos dela. Quem escreve a frase é o julgador, e a parte só obtém o julgamento se mostrar, com o documento ao lado, que a frase não se sustenta; por isso a falha só se aponta com prova, e as travas abaixo são redundantes de propósito.

**Quando se aplica.** A toda peça que ataca decisão que não julgou o mérito: não conhecimento, inadmissão, negativa de seguimento, recurso julgado prejudicado, extinção sem resolução do mérito.

**Duas expressões desta seção.** Declaração de barreira é a frase da decisão que serve de motivo para não julgar o pedido. Documento do processo é a peça dos autos que se pode abrir e conferir (despacho, certidão, ofício, petição, procuração, ata, acórdão anterior), identificada pelo nome, pela data e pela página ou pelo evento.

**Ação exigida.**

1. Antes da primeira linha da peça, copiar, entre aspas, cada declaração de barreira da decisão atacada e separá-las em três espécies. A primeira é a declaração sobre fato do processo: que um prazo foi fixado, que uma intimação foi entregue, que falta procuração, que a matéria não foi suscitada, que a parte não impugnou um fundamento, que a parte pediu o que não pediu. A segunda é a declaração de enquadramento: que o recurso pede reexame de prova, que a ofensa à Constituição é reflexa, que a matéria é infraconstitucional, que o caso se ajusta a um tema, sem dizer qual prova teria de ser reexaminada nem qual lei teria de ser interpretada. A terceira é a fórmula que serve a qualquer processo: o parágrafo ou a ementa que não cita ato nem página deste processo.
2. Para cada declaração sobre fato do processo, abrir o documento do processo a que ela se refere e ler o documento inteiro. O resultado vai ao quadro de prova, com cinco colunas: a frase literal da decisão; onde a decisão a escreve (documento e página ou evento); o que o documento do processo registra; qual é o documento do processo, com a data e a página ou o evento; e o trecho literal desse documento.
3. Montar o segundo quadro, com o que a parte escreve e o que a decisão responde, uma linha para cada argumento capaz de mudar o resultado. A obrigação de responder vale para os dois lados: a parte impugna cada fundamento da decisão (Súmula 283 do STF; Súmula 287 do STF: "Nega-se provimento ao agravo, quando a deficiência na sua fundamentação, ou na do recurso extraordinário, não permitir a exata compreensão da controvérsia"), e a decisão enfrenta os argumentos da parte, porque não se considera fundamentada a que "não enfrentar todos os argumentos deduzidos no processo capazes de, em tese, infirmar a conclusão adotada pelo julgador" (art. 489, § 1º, IV, do CPC; art. 93, IX, da CR). A decisão que incorre nessa conduta é omissa (art. 1.022, parágrafo único, II, do CPC), e a linha sem resposta vai primeiro aos embargos de declaração.
4. Na peça, a declaração sobre fato do processo que o documento desmente se ataca como premissa de fato equivocada, com os precedentes que o Supremo tem sobre isso (`recurso-extraordinario-stf-cordioli`, § 3; cópia desta seção no § 10 de lá), porque conferir em um documento do processo se um ato existe não é reexaminar prova. A declaração de enquadramento se ataca mostrando que a decisão não indica a prova nem a lei de que fala. A fórmula se ataca mostrando que ela não cita ato nem página do processo.
5. A peça afirma, sem atenuar, o que a prova mostra: transcreve a frase da decisão, transcreve o trecho do documento do processo, indica as duas páginas e diz que a decisão declara fato que o processo não contém. O efeito se diz por inteiro: a declaração fechou o julgamento do pedido, e a parte ficou sem a apreciação que a Constituição lhe garante (art. 5º, XXXV). Havendo capítulo de direitos humanos, os dois quadros são a prova da falta de decisão fundamentada e da ineficácia do recurso interno.

**Travas de segurança.** São redundantes de propósito: cada uma, sozinha, impede que entre na peça uma acusação sem prova, e nenhuma dispensa as outras.

1. Leitura inteira. A linha do quadro de prova só nasce de documento do processo lido por inteiro nesta sessão, no texto extraído dos autos. Resumo, anotação de sessão anterior, lembrança do titular e trecho achado por busca de palavra não servem de prova.
2. Citação literal dos dois lados. A linha traz, entre aspas, a frase da decisão e o trecho do documento do processo, cada um com a página ou o evento. Paráfrase não entra no quadro.
3. Conferidor. Antes de a peça citar o quadro, rodar `python scripts/conferir_quadro_de_prova.py quadro.md --autos <pasta dos textos extraídos>` (o programa acompanha esta skill). Ele reprova a linha sem as cinco colunas, sem aspas, sem página, ou cujo trecho não esteja, palavra por palavra, no texto do processo. Linha reprovada não vai à peça. O programa não decide se o julgador errou; só barra a linha sem prova.
4. Segunda leitura independente. Outro agente, ou uma leitura nova feita do zero, recebe só a frase da decisão e os autos, sem o quadro, e responde se o processo a confirma ou a desmente. Se a resposta divergir do quadro, a linha sai da peça.
5. Dúvida fica fora. A declaração que o documento não permite conferir, ou que admite duas leituras, não entra na peça: vai à lista do que falta medir, entregue ao titular. Afirmar erro de fato que o processo não prova é o que a lei chama de "alterar a verdade dos fatos" (art. 80, II, do CPC), e dá ao tribunal o motivo para multar a parte e para não julgar outra vez.
6. Fato, e não intenção. A peça diz o que a decisão escreve e o que o documento registra. Não atribui intenção a quem decidiu e não usa contra o julgador palavras como mentira, falsidade, fraude ou má-fé, porque o art. 78 do CPC veda "expressões ofensivas nos escritos apresentados" e a ofensa desvia o julgamento da prova para o tom.
7. Só o que muda o resultado. Embargos de declaração e agravo interno levam apenas as linhas capazes de mudar o resultado, porque os embargos "manifestamente protelatórios" têm multa de até dois por cento do valor da causa (art. 1.026, § 2º) e o agravo interno "manifestamente inadmissível ou improcedente em votação unânime" tem multa de um a cinco por cento (art. 1.021, § 4º).
8. Medição de texto repetido. A contagem de frases iguais entre duas decisões do mesmo processo só entra na peça quando prova que um argumento ficou sem resposta, com o número e o que ele prova.
9. Quem assina confere. Os dois quadros vão ao titular e ao advogado junto com a peça, antes do protocolo, com a lista das linhas que ficaram fora e o motivo de cada uma.

**Conferência antes de entregar.** Cada afirmação da peça de que a decisão declara fato que o processo não contém corresponde a uma linha aprovada do quadro de prova; o conferidor rodou com a pasta dos autos e não reprovou linha usada; a segunda leitura foi feita; a lista do que ficou fora foi entregue. Textos de lei e da súmula lidos em 07/12/2026 em https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13105.htm e https://jurisprudencia.stf.jus.br.

## Referências rápidas

| Ponto | Referência |
|---|---|
| Cabimento do RE de Turma Recursal | Súmula 640/STF |
| Prequestionamento ficto | Art. 1.025, CPC; Súmula 356/STF |
| Fundamentação aparente | Art. 93, IX, CR; art. 489, §1º, IV-V, CPC |
| Repercussão geral presumida (acórdão contrário à súmula STF) | Art. 1.035, §3º, I, CPC |
| Inadmissão por tema de repercussão geral, inclusive Temas 181, 339 e 660 | Agravo interno na origem: art. 1.030, I, "a", e § 2º, CPC; Rcl 99.545 AgR (Segunda Turma, 26/10/2026) |
| Decisão de inadmissão mista (tema e fundamento autônomo) | Agravo interno e agravo em recurso extraordinário, juntos: Rcl 80.679 AgR (Primeira Turma, 06/10/2025) |
| Tema 660 — violação ao contraditório e ao devido processo quando a aferição depende de norma infraconstitucional | ARE 748.371/MT (j. 06/06/2013) |
| Tema 339 — fundamentação sucinta | AI 791.292 QO-RG, Plenário, Rel. Min. Gilmar Mendes, 23/06/2010 |
| Admissão parcial não limita o STF | Súmula 528/STF — argumento favorável ao recorrente |
| Esgotamento de vias internas | CADH art. 46; art. 5º, 2, "b", Protocolo Facultativo ao PIDCP |
| Prevenção por processo conexo (Reclamação) | Art. 69, caput, RISTF |

## Economia de interação (regra transversal)

- Ações reversíveis: executar sem pedir confirmação; registrar a decisão tomada.
- Dúvidas: acumular e fazer UMA pergunta multi-item ao fim do bloco de trabalho, nunca uma por vez.
- Fatos mutáveis do caso (números, decisões, caminhos) ficam no arquivo de estado do projeto, e não na skill, que guarda só o método.
- Fim de resposta de execução = evidência (paths, tamanhos, timestamps), não lista de tarefas para o usuário.

## Morte de pessoa: "faleceu", "falecido", "morreu" — nunca "morto em"

**Quando se aplica:** em todo texto, em qualquer campo (título, corpo, resumo, legenda, crédito, lâmina, peça, carta, e-mail, relatório, nota, tradução), sempre que se mencionar que uma pessoa morreu.

**Ação exigida:** escrever "falecido em 2019", "falecida em 2022", "que faleceu em 11 de fevereiro de 2019", "faleceu em 2019" ou "morreu em 2019". É vedado o aposto "Fulano, morto em [data]", e vedada a forma "foi morto" quando ninguém o matou. "Assassinado", "executado" ou "morto por [autor]" só cabem quando a morte foi causada por outra pessoa e a fonte o prova.

**Por quê:** "morto" é particípio de dois verbos, "matar" e "morrer"; no aposto, o leitor entende morte causada por outrem, como se a pessoa tivesse sido assassinada, e a frase soa pejorativa para quem faleceu e para a família.

**Fontes de língua:** José Maria da Costa, na coluna Gramatigalhas do Migalhas ("Morto ou falecido", 8/12/2021), respondendo a leitores que perguntavam justamente sobre a frase "Fulano de Tal, grande jurista, morto em 2010", ensina que a forma é gramatical, mas ambígua entre morte natural e assassinato, e que se deve preferir "falecido" ou, sendo o caso, "assassinado" (https://www.migalhas.com.br/coluna/gramatigalhas/356171/morto-ou-falecido). Napoleão Mendes de Almeida (Gramática Metódica, 34. ed., 1986, p. 370) trata "falecer" e "morrer" como sinônimos perfeitos, e Rui Barbosa escreveu que no naufrágio do Lusitânia "faleceram mil e tantas pessoas": "falecer" serve também para morte em acidente, como a do Jornalista Ricardo Boechat, na queda de helicóptero de 11/02/2019 (citações reunidas em https://www.recantodasletras.com.br/gramatica/4634646). Os comunicados oficiais usam a mesma palavra: a Associação Paulista de Magistrados "comunica o falecimento" do Desembargador Laércio Laurelli, em 26/12/2022 (https://apamagis.org.br/comunicado-de-falecimento-exmo-des-laercio-laurelli-aposentado/).

**Exemplos:**

- Errado: "o Jornalista Ricardo Boechat, um dos mais conhecidos do país, morto em 2019". Certo: "o Jornalista Ricardo Boechat, um dos mais conhecidos do país, falecido em 2019".
- Errado: "o Desembargador Laércio Laurelli, aposentado do Tribunal de Justiça de São Paulo, morto em 2022". Certo: "o Desembargador Laércio Laurelli, aposentado do Tribunal de Justiça de São Paulo, falecido em 2022".

**Tradução:** o texto em outra língua usa o verbo neutro de morrer ("who died in 2019", "décédé en 2019", "fallecido en 2019", "verstorben 2019"), nunca o de matar ("killed", "tué", "getötet").

**Conferência antes de entregar ou publicar:** procurar no texto inteiro "morto em", "morta em", "mortos em", "mortas em", ", morto" e ", morta"; cada ocorrência que não descreva morte causada por outra pessoa, provada pela fonte, troca-se por "falecido em", "falecida em" ou "que faleceu em". A regra não alcança "ameaça de morte", "pena de morte" e as demais expressões em que "morte" é substantivo.

## Fontes, crédito e tendência

**Quando se aplica:** a todo documento de saída desta skill (peça, matéria, parecer, relatório, ensaio, trabalho acadêmico, nota) que use fato, argumento ou texto tirado de obra de terceiro, e a toda argumentação que invoque a finalidade de uma reforma legal ou uma tese ainda em formação nos tribunais superiores.

**Ação exigida:**

1. **O crédito vai no documento, não na skill.** Toda afirmação tirada de obra catalogada sai com a referência no ponto de uso. A skill guarda só o catálogo; nenhuma fonte fica creditada apenas nela. Fonte de método (texto didático, skill de terceiro) não entra em peça; em relatório, entra na lista de fontes de método. Lei, súmula, tema e código vão no corpo do texto, sem referência; na matéria jornalística, o crédito vai no texto com o endereço completo, sem nota.
1-A. **A forma da referência segue a função e o limite, e se escolhe antes da primeira linha**. Referência **ao fim do parágrafo**, entre parênteses, com o endereço completo, quando a fonte é o eixo do que o parágrafo afirma e o leitor deve vê-la enquanto lê (paráfrase que sustenta a tese, precedente que se pede aplicar, obra do orientando do relator); é a forma natural da matéria, do relatório, do parecer, do texto acadêmico sem limite de laudas e do que se lê em tela. **Nota de rodapé** quando a referência é apoio, não eixo (cadeia de precedentes no mesmo sentido, dados bibliográficos completos, transcrição longa, observação lateral); é a forma da peça extensa, do documento com limite de páginas e do que se imprime, porque mantém o corpo legível e as laudas sob controle. **Uso híbrido** no mesmo documento é permitido com duas condições: a mesma função recebe sempre a mesma forma (eixo no parágrafo, apoio no rodapé) e a mesma fonte nunca aparece das duas formas. A escolha (fim de parágrafo, rodapé ou híbrida) e o seu motivo (limite de laudas, meio de leitura, destinatário) ficam na ficha de entrega da peça (a anotação, feita antes da redação, do destino, do sistema de protocolo, do prazo, do formato e da forma de citação) ou no estado do projeto, e valem para o documento inteiro.
2. **Catálogo:** `references/fontes-abertas-re.md` desta skill, com autor, licença, endereço de origem, SHA-256 do exemplar e as formas de referência prontas por obra. Obra nova entra no catálogo antes de ser usada; obra que não está nele só entra no documento depois de conferida no exemplar.
3. **Licença decide o uso:** ato oficial transcreve-se com a fonte (Lei n.º 9.610/1998, art. 8º, IV); obra Creative Commons cita-se em trecho com crédito e página; código MIT adapta-se mantendo o aviso; texto sem licença e dissertação só em citação curta ou paráfrase com "Cf."; domínio público (autor falecido há mais de setenta anos, art. 41 da mesma lei) transcreve-se com crédito, depois de conferida a data da morte.
4. **Dissertação orientada ou examinada por ministro** do STF ou do STJ, e tese do próprio ministro: registrar orientador e banca no catálogo e usar a obra como argumento de coerência do julgador (o que ele aprovou em banca ou escreveu, confrontado com o voto que o contrarie), com a referência da obra e a do voto, nunca como ataque pessoal.
5. **Evolução dos institutos:** ao argumentar com a finalidade de uma norma, dizer no documento qual reforma criou a regra, que problema ela dizia resolver e qual contra-reforma a seguiu, com a exposição de motivos ou o texto oficial como fonte; só entra no documento o que tiver fonte oficial.
6. **Tendência:** o que ainda não é direito vigente (tema de repercussão geral afetado sem mérito, repetitivo afetado, ação de controle concentrado pendente, projeto de lei, enunciado de fórum ou jornada) vive na lista de vigilância do projeto em curso (`vigilancia-tendencias.md` na pasta do projeto, com fonte, data e estado), e entra no documento como tese por vir, nunca afirmada como direito vigente.
7. **Conferência antes de entregar:** percorrer o texto pronto e, para cada obra do catálogo usada, confirmar que a referência está no ponto de uso, que o endereço abre, que a página citada existe no exemplar e que a forma escolhida na ficha (fim de parágrafo, rodapé ou híbrida) foi mantida em todo o documento, sem fonte repetida nas duas formas; o passo soma-se à lista de revisão final desta skill.

**Por quê:** quem lê a peça precisa conferir cada fonte no ponto em que ela sustenta a afirmação; a forma da referência acompanha a função da fonte e o limite de laudas; e a licença de cada obra decide quanto dela se pode reproduzir.

## Primeira leitura: a de quem nada sabe

**Quando se aplica:** a todo texto desta skill que sai para leitor de fora, em toda versão entregue, a começar pela primeira, e antes de qualquer outra revisão. É a primeira de seis leituras de revisão (quem nada sabe, quem decide, o adversário, a língua, os conferidores, a entrega).

**Ação exigida:** lê-se o texto na ordem em que o destinatário o lerá, sem recorrer ao que o redator sabe do caso. O leitor presumido muda com o documento: na peça, o julgador que nunca viu os autos; na petição a órgão internacional, o funcionário estrangeiro que não conhece o direito nem as instituições do Brasil; no parecer e na minuta, o advogado que não acompanhou o projeto; na matéria e no carrossel, o leitor de fora da cidade e do meio forense. A cada frase perguntam-se quem, o quê, qual, onde e quando. Marca-se cada termo de ofício, sigla, pessoa, órgão, objeto, documento ou fato usado antes de ser explicado, e cada artigo definido ou pronome sem referente já apresentado. Cada marca se corrige no ponto da primeira menção, com a explicação na própria frase. Quando a sessão dispõe de agente auxiliar, a leitura é feita por um agente que recebe só o texto, sem contexto algum do caso, e devolve a lista do que não entendeu; a lista vai à resposta.

**Por quê:** quem escreveu o texto conhece o caso e não percebe o que falta ao leitor que não o conhece; a leitura neutra, feita desde a primeira versão, mostra esses defeitos antes que o texto saia.

## Título como ementa e título que abre o texto

### Título como ementa do que encabeça

**Quando se aplica:** a todo título, subtítulo, intertítulo e legenda de quadro em texto (peça, matéria, parecer, relatório, ensaio, nota, resposta longa na conversa), em qualquer nível de capitulação. Ficam de fora os títulos que a forma da peça impõe e que, por isso, nomeiam a parte em vez de resumi-la: o endereçamento; "Dos fatos", que encabeça a abertura da peça dirigida a julgador, cujos primeiros parágrafos já dizem o caso, a fase atual e a providência pedida; "Dos pedidos"; "Dos documentos que acompanham o recurso"; e o rol de anexos. Fica de fora também a manchete de matéria jornalística, com a sua linha-fina, que segue regra própria.

**Ação exigida:** o título afirma, com sujeito, verbo e o nome de quem praticou o ato, o fato ou a tese que os parágrafos abaixo dele provam, de modo que o leitor saiba o que vai ler antes de ler. São vedados o título que só nomeia o tema ("O mandado de segurança", "Da violação ao artigo 93", ou "Dos fatos" em qualquer lugar que não seja a abertura da peça), o título que anuncia sem dizer ("O que se passou no tribunal"), o título que só se entende depois de ler o corpo ("A questão alcança todo recurso"), a pergunta enigmática, o rótulo de duas ou três palavras e o travessão (salvo na legenda de quadro e de tabela, "Quadro 1 — ...", forma que a ABNT impõe), inclusive nos modelos "Art. [X] da CR — [descrição]" (`agravo-re-stf-br`) e "TESE 1 — [título]", que passam a usar dois-pontos ou a frase inteira. A segunda idéia entra por conjunção. Título longo não é defeito quando cada palavra carrega fato; título curto que esconde o fato é defeito.

**Conferência antes de entregar:** ler só os títulos, em seqüência, sem o corpo. Eles têm de contar a peça inteira, com agentes, atos e datas; em peça, os primeiros parágrafos de "Dos fatos" a resumem, e a seqüência dos títulos que vêm depois é a ementa dela. Título que não se entende sozinho volta à escrita.

**Por quê:** o título vago obriga o leitor a ler o corpo para saber o que o título devia anunciar, ao passo que o título que diz o fato permite ler a peça pela seqüência dos títulos.

**Exemplos** (redigidos para ilustrar a regra; não vêm de peça real): errado: "1.1 O processo administrativo e os atos que a Recorrente submeteu ao Poder Judiciário"; certo: "1.1 O mandado de segurança de 2019 atacou três atos coatores do Secretário de Estado da Fazenda no processo administrativo fiscal: o auto de infração lavrado sem intimação da empresa, a defesa declarada intempestiva antes do fim do prazo e a multa dobrada sem lei que a preveja". Errado: "5. Da repercussão geral"; certo: "5. A pergunta deste recurso, se o tribunal pode deixar de julgar o recurso pela falta de um documento que a certidão dos autos registra como juntado, repete-se em todo recurso inadmitido pela mesma fórmula, e aqui deixou sem julgamento a defesa da Recorrente contra a multa".

### Artigo no título que abre o texto

No título que abre o texto (manchete, linha-fina, título de relatório, assunto de e-mail, primeira lâmina), nada foi apresentado antes: ali o definido só cabe para o nome próprio, para o termo que o próprio título já apresentou e para a parte de coisa já apresentada que o substantivo identifica; o resto entra pelo indefinido ou com o qualificativo que diz o que o objeto é. O intertítulo e o título de seção vêm depois do texto que apresenta o objeto e seguem a regra "Título como ementa"; o endereçamento e os títulos que a forma da peça impõe ficam fora.

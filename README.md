# Skills de recurso aos Tribunais Superiores: recurso extraordinário e agravo em recurso extraordinário

Duas skills para o trabalho com recursos ao Supremo Tribunal Federal — STF. Skill é uma pasta de instruções que um assistente de inteligência artificial lê antes de executar uma tarefa; estas seguem o formato aberto Agent Skills (https://agentskills.io/specification), de modo que servem ao Claude e aos demais assistentes que adotam o formato.

## Aviso

As skills pressupõem a leitura integral dos autos, antes de qualquer diagnóstico ou linha da peça, e a conferência da peça por advogado regularmente inscrito na Ordem dos Advogados do Brasil — OAB antes do protocolo. Elas orientam o método de trabalho e não substituem o advogado, não garantem resultado e não dispensam conferir, na fonte oficial e na data do uso, cada lei, súmula, tema e precedente que citam, porque o texto e a jurisprudência mudam depois da última leitura registrada nelas.

## As duas skills

`recurso-extraordinario-stf-cordioli` rege a interposição e as razões do recurso extraordinário (art. 102, III, da Constituição da República) e as contra-razões: a ordem de trabalho antes da primeira linha, a estrutura da peça, o mérito centrado no dispositivo constitucional, o capítulo de Direitos Humanos ligado ao art. 14 do Pacto Internacional sobre Direitos Civis e Políticos, as súmulas e os temas que barram o recurso, o caminho do recurso na origem e no STF, e o ataque à decisão que declara, como motivo para não julgar o mérito, fato que o processo não contém.

`agravo-re-stf-cordioli` rege o agravo do art. 1.042 do Código de Processo Civil — CPC contra a inadmissão do recurso extraordinário e o agravo interno do art. 1.030, § 2º, do CPC, cabível quando a inadmissão aplica tema de repercussão geral: a leitura dos autos, a escolha do recurso que cabe contra cada fundamento, a fórmula de afastamento de cada súmula defensiva do STF, o mérito, a consulta ao andamento no STF e o mesmo ataque à decisão que impede o julgamento do mérito.

Cada SKILL.md traz o método e remete aos arquivos da pasta `references`, que o assistente lê só quando a tarefa pede, e à pasta `scripts`, com dois programas: o `conferir_quadro_de_prova.py`, que confere o quadro em que a peça confronta a frase da decisão com o trecho do documento do processo, e o `conferir_peca_stf.py`, descrito adiante. O primeiro exige a pasta dos textos extraídos dos autos e reprova a linha sem as cinco colunas, sem aspas, sem o nome do arquivo e a página, ou cujo trecho não está, palavra por palavra, no arquivo e na página indicados. O código de saída 0 só atesta essa coincidência: o programa não lê sentido, não decide se o julgador errou e não dispensa a leitura integral, a segunda leitura independente e a revisão do advogado. O ensaio `tests/teste_regressao.py` reúne os casos de ataque já conhecidos e roda a cada alteração do programa. O programa requer Python 3, sem outra biblioteca:

```
python scripts/conferir_quadro_de_prova.py quadro.md --autos pasta_dos_textos_extraidos
```

A pasta `scripts` traz também, desde a versão 1.4.0, o programa `conferir_peca_stf.py`, que lê a peça em Markdown e aponta onde reler: as fórmulas com que a parte limita o que sustenta ou confessa a pesquisa que não fez, os títulos de mérito sem dispositivo da Constituição, os trechos repetidos entre seções, o capítulo de direitos humanos que falta, a seção que termina em quadro, os trechos da versão anterior que não estão na nova e, na seção 7, cada precedente citado, comparado com `references/precedentes-lidos.md`, a lista dos precedentes lidos por inteiro, com o uso e o limite de cada um. O precedente que não consta da lista lê-se no inteiro teor antes de a peça sair. O programa não decide nada e requer só Python 3. Com a opção `--so-precedentes`, roda apenas a conferência dos precedentes, que serve também ao agravo interno, ao agravo do art. 1.042 e à reclamação:

```
python scripts/conferir_peca_stf.py peca.md versao_anterior.md
python scripts/conferir_peca_stf.py --so-precedentes peca.md
```

Os dois programas e a lista dos precedentes estão nas duas pastas, em cópias idênticas, para que cada skill funcione sozinha quando instalada sem a outra.

## Sigilo dos autos

Os dois programas rodam só no computador de quem os usa: lêem o quadro, a peça e a pasta dos textos extraídos dos autos, não gravam nem alteram arquivo, não se conectam à internet e não enviam a ninguém o conteúdo do processo. O que o assistente de inteligência artificial faz com os autos que recebe depende do serviço contratado e da configuração da conta, e não destas skills; quem trabalha com processo sob Segredo de Justiça confere essas condições antes de entregar os autos ao assistente.

## Versões

O arquivo `CHANGELOG.md` registra, por versão, a data, o que mudou nas skills e nos programas e a data em que as fontes foram relidas.

## Como instalar

As duas skills se completam e se instalam juntas.

No Claude Code, registra-se este repositório como marketplace (catálogo de plugins, que são pacotes de extensão) e instala-se o plugin das duas skills:

```
/plugin marketplace add fcg17955/skills-recursos-stf
/plugin install recursos-stf@skills-recursos-stf
```

Sem o sistema de plugins, basta copiar cada pasta para `~/.claude/skills/`.

No aplicativo do Claude (claude.ai e aplicativo de computador), baixa-se, na página da versão mais recente, https://github.com/fcg17955/skills-recursos-stf/releases/latest, o arquivo `.zip` de cada skill, já montado com a pasta e o `SKILL.md` dentro dela; depois, envia-se cada arquivo pela página de envio da conta, https://claude.ai/plugins/new/upload; a execução de código precisa estar ligada na conta. O arquivo "Source code (zip)" da mesma página traz o repositório inteiro e não serve para esse envio. O passo a passo oficial está em https://support.claude.com/en/articles/12512180-using-skills-in-claude.

Pela API do Claude, envia-se cada pasta pelos endpoints (endereços do serviço) `/v1/skills`, e a requisição lista a skill em `container.skills`, com a ferramenta de execução de código ligada, conforme https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview.

No Codex, da OpenAI, copia-se cada pasta para `$HOME/.agents/skills`, que vale para todos os projetos do usuário, ou para a pasta `.agents/skills` do projeto, conforme https://learn.chatgpt.com/docs/build-skills, página lida em 07/12/2026. A mesma página informa que as skills avulsas funcionam também no aplicativo de computador do ChatGPT, mas não descreve como enviar a ele uma pasta ou um arquivo `.zip`, nem diz quais planos têm o recurso; quem usa o ChatGPT confere essas condições na página antes de instalar.

Em outro assistente compatível com o formato Agent Skills, copia-se cada pasta para o diretório de skills que o assistente indicar.

## Datas e ortografia

Os textos de lei, súmula, tema e precedente foram lidos na fonte oficial nas datas que cada arquivo registra, a última em 20/12/2026. A ortografia é a anterior ao Acordo Ortográfico de 1990 (idéia, seqüência, vôo).

## Elaboração

As skills foram redigidas com o Claude, assistente de inteligência artificial da Anthropic, no aplicativo Claude e no Claude Code; os registros de trabalho mostram os modelos Claude Opus 5.5, Claude Fable 5.1 e Claude Fable 5.2. O autor dirigiu, revisou e aprovou cada regra, e responde pelo conteúdo. Nenhuma outra ferramenta de inteligência artificial foi usada na redação destas duas skills.

## Colaboradores

Relatos de erro e propostas de alteração são bem-vindos, nas condições do arquivo `CONTRIBUTING.md`. Cada proposta aceita será creditada aqui, abaixo do autor, com o nome de quem a escreveu. Ainda não há colaboradores.

## Sobre o autor

Fernando Cordioli Garcia é Bacharel em Direito pela Universidade do Planalto Catarinense (2003), Especialista em Direito Material e Processual Civil e em Direito e Gestão Judiciária para Magistrados. Foi Advogado, inscrito na OAB/SC sob o n.º 19.604, de 2004 a 2007, e Juiz de Direito do Tribunal de Justiça de Santa Catarina de 2007 a 2016. Pesquisa Direitos Humanos e a Lei Orgânica da Magistratura Nacional.

Currículo Lattes: https://lattes.cnpq.br/9630173863817943
ORCID: https://orcid.org/0009-0005-8207-3581
LinkedIn: https://www.linkedin.com/in/fernando-cordioli-garcia-5a773629b/

## Licença e crédito

Copyright (c) 2026 Fernando Cordioli Garcia. Os arquivos deste repositório estão sob a licença Creative Commons Atribuição 4.0 Internacional (CC BY 4.0), cujo texto integral está no arquivo `LICENSE`. Qualquer pessoa pode copiar, distribuir e adaptar o material, inclusive para fim comercial, desde que dê o crédito ao autor, indique a licença e diga se fez alterações. Forma de crédito: "Fernando Cordioli Garcia, skills recurso-extraordinario-stf-cordioli e agravo-re-stf-cordioli, licença CC BY 4.0", seguida do endereço https://github.com/fcg17955/skills-recursos-stf.

As obras e a skill de terceiro aproveitadas, com autor, licença e endereço, estão em `THIRD_PARTY_NOTICES.md`.

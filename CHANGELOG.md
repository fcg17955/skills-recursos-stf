# Registro de versões

Cada versão diz a data, o que mudou e a data em que as fontes foram relidas. O número tem três partes: a primeira muda quando o método muda a ponto de o trabalho feito pela versão anterior precisar de revisão; a segunda, quando entra regra ou programa novo; a terceira, quando se corrige erro ou se atualiza fonte.

## Versão 1.1.0, de 15/12/2026

Na skill do agravo, o arquivo das súmulas defensivas ganhou o Grupo H: o catálogo integral das súmulas do Supremo Tribunal Federal sobre o recurso extraordinário e o agravo, cinqüenta e sete, e mais onze sobre outros agravos, citadas para que não se confundam com ele, com o texto oficial inteiro de cada uma, lido em 15/12/2026 na pesquisa de jurisprudência do Tribunal, e o estado de cada uma (vigente, superada ou cancelada), com a norma ou o acórdão que funda a superação. Todas as súmulas citadas no arquivo passaram a ser transcritas por inteiro, conferidas por programa contra o texto oficial; além disso, entraram as fórmulas de afastamento das Súmulas 733 e 735. Nas duas skills, o cabimento ganhou seção própria, com o mesmo texto nas duas: o recurso extraordinário cabe da causa decidida em única ou última instância, esgotados os recursos ordinários da origem (CR, art. 102, III; Súmula 281); na Justiça comum, interpõe-se ao mesmo tempo que o recurso especial, em petições distintas (CPC, arts. 1.029 e 1.031; Súmula 126 do STJ), com um agravo para cada recurso inadmitido (art. 1.042, § 6º); quem espera o julgamento do recurso especial perde a questão constitucional que já estava no acórdão de segundo grau; nas Justiças Eleitoral e do Trabalho, não cabe recurso extraordinário direto contra acórdão de TRE ou de TRT, nem, em qualquer Justiça, contra decisão monocrática ou contra a parte do acórdão ainda sujeita a embargos infringentes. A lista dos tribunais de origem passou a incluir o STM e o juiz de primeiro grau nas causas de alçada (Súmula 640). No catálogo, a ficha oficial de cada súmula foi lida uma a uma, e o que ela anota vai transcrito ao lado do estado.

Esta versão reúne também a revisão de 13/12/2026, que não chegou a ser publicada com número próprio: revisão do conteúdo jurídico das duas skills, com cada lei, súmula e acórdão relido na fonte em 13/12/2026: o texto das súmulas e as ementas na pesquisa de jurisprudência do Supremo Tribunal Federal (https://jurisprudencia.stf.jus.br), o Regimento Interno no exemplar oficial e as leis no portal da Presidência da República.

Na skill do agravo, a lista dos tribunais de origem perdeu o TRT e o TRE, porque contra acórdão deles cabe recurso na própria Justiça especializada, e não recurso extraordinário direto. O prequestionamento ficto passou a trazer a condição que o art. 1.025 do CPC impõe, o reconhecimento do vício pelo tribunal superior, como a skill do recurso extraordinário já dizia. As Súmulas 285, 286, 287, 399, 400, 432, 527 e 528 passaram a ser transcritas por inteiro, na redação oficial. A Súmula 527 deixou de ser apresentada como óbice atual, porque a Súmula 640 a contraria nas causas de alçada e nos Juizados Especiais. O Tema 339 deixou de ser descrito como tema que protege o recorrente, porque a origem o usa para negar seguimento sempre que o acórdão tem alguma fundamentação. Saiu também a frase de que o STJ admite recurso contra decisão liminar pela Súmula 86, porque essa súmula trata de outra coisa.

Nas duas skills, o prazo do agravo passou a separar os regimes: quinze dias úteis no cível; quinze dias corridos no penal, com a suspensão de fim de ano do art. 798-A do CPP; três dias no eleitoral. Como nenhum precedente achado fixa o prazo do agravo interno do art. 1.030, § 2º, em processo penal, no tribunal de origem, a skill manda conferi-lo no regimento dele. Na skill do recurso extraordinário, a remissão ao Regimento Interno sobre a recusa de plano do recurso passou a citar a alínea certa. O ensaio `tests/teste_regressao.py` passou sem falha depois das mudanças.

## Versão 1.0.1, de 07/12/2026

A skill de agravo em recurso extraordinário passou a chamar-se `agravo-re-stf-cordioli`, no lugar de `agravo-re-stf-br`, para que as skills do autor tenham o mesmo padrão de nome. O método não mudou. Quem instalou a versão 1.0.0 apaga a pasta `agravo-re-stf-br` e instala a nova; pelo Claude Code, basta atualizar o plugin.

No mesmo dia, o repositório passou a aceitar relatos de erro e propostas de alteração, nas condições do `CONTRIBUTING.md`, e o README ganhou a seção "Colaboradores".

No mesmo dia, o repositório recebeu o arquivo CITATION.cff, com os dados para citar as skills, que o GitHub mostra no botão "Cite this repository", e a versão foi marcada como publicação (release) no GitHub.

Ainda no mesmo dia, a publicação da versão recebeu um arquivo `.zip` por skill, pronto para o envio ao aplicativo do Claude. O README passou a explicar a instalação no Codex e o que a documentação da OpenAI diz sobre o ChatGPT.

## Versão 1.0.0, de 07/12/2026

Primeira publicação das skills `recurso-extraordinario-stf-cordioli` e `agravo-re-stf-br` (nome que a skill tinha nesta versão), com o programa `conferir_quadro_de_prova.py` e o ensaio `tests/teste_regressao.py`. Os textos de lei, súmula, tema e precedente foram lidos na fonte oficial nas datas que cada arquivo registra, a última em 07/12/2026.

No mesmo dia, sem mudança no método das skills, o repositório recebeu este registro de versões e, no README, a explicação das duas cópias do programa e as seções sobre o sigilo dos autos e as versões.

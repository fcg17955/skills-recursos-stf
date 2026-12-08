# Registro de versões

Cada versão diz a data, o que mudou e a data em que as fontes foram relidas. O número tem três partes: a primeira muda quando o método muda a ponto de o trabalho feito pela versão anterior precisar de revisão; a segunda, quando entra regra ou programa novo; a terceira, quando se corrige erro ou se atualiza fonte.

## Versão 1.0.1, de 07/12/2026

A skill de agravo em recurso extraordinário passou a chamar-se `agravo-re-stf-cordioli`, no lugar de `agravo-re-stf-br`, para que as skills do autor tenham o mesmo padrão de nome. O método não mudou. Quem instalou a versão 1.0.0 apaga a pasta `agravo-re-stf-br` e instala a nova; pelo Claude Code, basta atualizar o plugin.

No mesmo dia, o repositório passou a aceitar relatos de erro e propostas de alteração, nas condições do `CONTRIBUTING.md`, e o README ganhou a seção "Colaboradores".

No mesmo dia, o repositório recebeu o arquivo CITATION.cff, com os dados para citar as skills, que o GitHub mostra no botão "Cite this repository", e a versão foi marcada como publicação (release) no GitHub.

Ainda no mesmo dia, a publicação da versão recebeu um arquivo `.zip` por skill, pronto para o envio ao aplicativo do Claude. O README passou a explicar a instalação no Codex e o que a documentação da OpenAI diz sobre o ChatGPT.

## Versão 1.0.0, de 07/12/2026

Primeira publicação das skills `recurso-extraordinario-stf-cordioli` e `agravo-re-stf-br` (nome que a skill tinha nesta versão), com o programa `conferir_quadro_de_prova.py` e o ensaio `tests/teste_regressao.py`. Os textos de lei, súmula, tema e precedente foram lidos na fonte oficial nas datas que cada arquivo registra, a última em 07/12/2026.

No mesmo dia, sem mudança no método das skills, o repositório recebeu este registro de versões e, no README, a explicação das duas cópias do programa e as seções sobre o sigilo dos autos e as versões.

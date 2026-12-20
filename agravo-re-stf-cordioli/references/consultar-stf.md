<!-- Arquivo de consulta da skill agravo-re-stf-cordioli. Ler quando o SKILL.md mandar. -->

# Consultar andamento e peças de ARE ou Reclamação já protocolado no STF

## 13. Consultar andamento e peças de ARE (ou Reclamação conexa) já protocolado no STF (verificado 20/07/2026)

Quando o objetivo não é redigir a peça, mas verificar a situação, a decisão ou baixar peças de um
ARE (ou de uma Reclamação Constitucional conexa) que já tramita no STF, duas rotas distintas
existem — não são intercambiáveis, e falhar em uma não significa falhar na outra:

- **Portal público** (`portal.stf.jus.br/processos/pesquisarProcesso.asp`) — não exige login,
  mas a busca pode falhar (HTTP 404) mesmo com termos corretos, em qualquer dos três modos
  (Por Número na Origem, Por Parte, Por Classe e Número). É falha do portal, não da rota — mas se
  falhar em todos os modos, não parar aí: seguir para a rota autenticada abaixo.
- **Sistema de peticionamento autenticado** (`peticionamento.stf.jus.br`) — exige login do
  advogado com certificado digital ICP-Brasil (token USB); a autenticação precisa ser feita pelo
  próprio advogado diretamente na aba controlada pela sessão. Tokens CAS de sessões externas
  (URL com `?ticket=ST-...`) são de uso único e vinculados à sessão que os gerou — não podem
  ser reaproveitados em outra aba; se o advogado colar um desses endereços, explicar isso e pedir
  que ele faça login diretamente na aba, em vez de tentar consumir o ticket.
  Uma vez logado, a busca interna (`/consulta`, campo "Digite classe e número do processo")
  funciona de forma confiável mesmo quando o portal público falha. A página "Visualizar
  Processos" (`/visualizarProcesso/{id}/1`) tem 5 abas — Resumo, Andamentos, Deslocamentos,
  Peças, Comunicações. A aba **Peças** tem um botão **"Download Todas Peças"** que baixa em um
  único ZIP todas as peças do processo (preferir sempre esse botão a baixar peça por peça); o
  ZIP às vezes demora dezenas de segundos para ser gerado no servidor — se a checagem imediata
  do diretório de downloads não mostrar o arquivo, aguardar e checar de novo antes de concluir
  que o arquivo não baixou.
- **Se o Relator não corresponde ao sorteio esperado**, verificar prevenção (art. 69, caput,
  RISTF): buscar, na mesma sessão autenticada, se o cliente tem outro processo anterior — em
  especial uma Reclamação Constitucional — contra as mesmas partes, distribuído ao mesmo
  Relator. A prevenção explica a distribuição direta sem sorteio, e o processo conexo pode
  conter fundamentação ou histórico relevante que não está no ARE em si.

---

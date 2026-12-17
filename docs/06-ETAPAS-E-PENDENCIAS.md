# Etapas e pendências

Plano inicial de 2026-11-04, sem datas de entrega assumidas. Os marcos abaixo organizam o trabalho; não representam versões já lançadas.

## Sequência proposta

| Marco | Entrega | Condição para concluir |
| --- | --- | --- |
| M0 — Documentação | Visão, diagnóstico, decisões e log organizados | Documentos coerentes, links conferidos e leitura do usuário |
| M1 — Base reproduzível | ROM, código, engine e compilador identificados | Hash compatível e ferramentas confirmadas |
| M2 — Compilação local | Binário produzido e testes registrados | Logs completos, hashes e bloqueios resolvidos ou delimitados |
| M3 — Primeira sessão jogável | Boot até fase, interação e saída | Cenários iniciais aceitos com evidências |
| M4 — Persistência e cobertura | Saves e variedade de cenas | Matriz executada com limites explícitos |
| M5 — Publicação | Repositório e instruções utilizáveis | Arquivos de publicação conferidos, créditos e reprodução claros |
| M6 — Tradução PT-BR | Jogo localizado após a aceitação da base estável | Inventário, revisão em contexto e regressão da tradução concluídos |
| M7 — Aplicativo Windows | Abrir o executável e jogar | Pacote testado sem ferramentas de desenvolvimento, com saves persistentes e sem configuração repetida |

O usuário priorizou M0 e a criação do GitHub público. Depois, pediu começar com a USA Rev 1 disponível. M1 foi estabelecido para esse perfil experimental e M2 tem um primeiro executável sem janela; M3 e os marcos de validação continuam abertos. Resultados em [Protótipo USA Rev 1](10-USA-REV1-BRINGUP.md).

## Pendências acionáveis

| ID | Ação | Estado | Dependência e resultado esperado |
| --- | --- | --- | --- |
| P01 | Revisar a documentação inicial | Concluída para início técnico | Onze páginas do Notion revisadas; estado atual, bloqueio e roteiro atualizados |
| P02 | Identificar a ROM de trabalho | Concluída para Rev 1; escopo alterado em D011 | USA v1.1 local validada por tamanho/hash; v1.0 deixou de ser pré-requisito do alvo próprio |
| P03 | Selecionar revisão de código/engine | Concluída | v0.0.17 e os três commits conferidos contra config/upstream.lock.json |
| P04 | Confirmar ambiente C/CMake | Concluída a verificação básica | MSVC/CMake/Ninja no E:, SDK funcional e programa mínimo compilado e executado |
| P05 | Repetir suíte com logs completos | Concluída com resultados por ambiente | Ubuntu: 307 aprovados e cinco pulos justificados. Windows: os testes de temporização e cadência passaram, e os dois erros de ligação HD foram reproduzidos. [Resultados e logs](05-VALIDACAO.md#suíte-pública-do-upstream) |
| P06 | Gerar fontes e compilar | Concluída para protótipo sem janela | 39 variantes AOT e interpretador de apoio; MSVC/CMake/Ninja, comandos e hashes registrados |
| P07 | Validar a primeira sessão | Sessão humana realizada e ações da V06 verificadas | Boot, entrada na fase e fluidez confirmados. A versão base e o piloto repetiram as ações de Jungle Hijinxs. A escuta em janela foi verificada em Reptile Rumble na V09. [Áudio em janela](32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#áudio-em-janela-na-caverna) [Roteiro de ações](31-INICIO-CAMPANHA-PT-BR.md#rolamento-barril-dk-e-troca-de-personagem-v06) |
| P08 | Validar persistência | Aprovada na Candy de Kongo Jungle, Monkey Mines e Gorilla Glacier | O progresso foi carregado em novos processos, com backup idêntico. Em Monkey Mines, o slot 1 reabriu na Candy e permitiu seguir até a arena de Master Necky. Em Gorilla Glacier, o slot 1 recuperou 00:28 e 21%. [Relatório da campanha](32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#visitas-de-serviço-em-monkey-mines) |
| P09 | Criar repositório público | Primeira prévia pública em código-fonte | [v0.1.0-beta.1](https://github.com/rya3n/donkey-kong-country-pc/releases/tag/v0.1.0-beta.1) para Windows x64. A validação do aplicativo portátil segue em P12 |
| P10 | Validar campanha e estabilidade | Campanha e reabertura verificadas na beta em 16/12. Escuta da Candy aprovada em 17/12 | [Correção de DKC-BUG-8](33-AUDITORIA-DE-AUDIO.md#validação-da-correção) verificada digitalmente na Candy e no bônus. Conferir a sincronia dos saltos e ouvir o primeiro bônus. Em 14/12, rota principal de 254.444 quadros e carga a frio (4.801 quadros em headless e Win32 GUI) revalidadas no candidato `2c81bb4` (`747738c7...`), com mesmos hashes de imagem, WRAM, áudio e `save.srm` (`f51056fe...`). Fim de partida (12.085 quadros) validado na bateria anterior (`efb522f`). V13 aprovada. Nove bônus em Kongo Jungle e visitas em Monkey Mines verificados. Ryan aprovou a escuta da caverna e da transição do Cranky (V09). DKC-BUG-5 segue como ocorrência isolada. Em DKC-BUG-7, Ryan aprovou a cópia de avaliação após a [correção de áudio](32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#estalos-na-troca-de-notas). Ryan salvou na Candy e voltou ao mapa sem ouvir estalos (V17). O teste com controle físico XInput (V12) aguarda equipamento. [Regressão final](05-VALIDACAO.md#regressão-completa-do-candidato-final-2026-12-10) · [Revalidação 2c81bb4](05-VALIDACAO.md#revalidação-da-campanha-e-reabertura-no-candidato-2c81bb4-2026-12-14) · [Áudio em janela](32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#áudio-em-janela-na-caverna) |
| P11 | Inventariar, traduzir e revisar PT-BR | Menus, abertura e 27 dicas do Cranky aprovados | 260 registros localizados e 86 preservados no inventário de 346. Abertura, fim de partida, saída nas fases, tonel Stop & Go, placas GRUTAS e placas da mina em Chimp Caverns (MINA, SAÍDA, ...RADA) validados em capturas e na auditoria V15 (298 regiões). Em 2026-12-17, as 27 dicas do Cranky (`P23–P28`) passaram por revisão editorial, tipográfica (`preserve_body` para `á`, `é`, `ó`) e de alinhamento simétrico (`patchset_sha256` `7d3a16b1...`), revalidadas em regressão completa. A nova rodada (`1fbb3b2f…`) atualizou três falas e revalidou as 27 dicas. Ryan aprovou as 27 dicas em 17/12/2026 (P23–P28). [Conferência das três dicas](05-VALIDACAO.md#três-dicas-revisadas-no-piloto-2026-12-17) · [Cobertura e pendências](15-PT-BR.md#cobertura-consolidada-e-pendências) |
| P12 | Preparar aplicativo Windows | Binário portátil x64 e pacote V19 atualizados (`2c81bb4`); V19 em Windows limpo pendente | Inspeção PE (`747738c7...`, apenas DLLs nativas Windows + UCRT, zero DLLs externas), saves e preferência F6 validados. Abertura direta em pasta portátil com espaços/acentos passou em `efb522f` e abertura portátil de 120 quadros passou em `2c81bb4`. Pacote atualizado pronto no E: (`Donkey Kong Country — Edição PT-BR/`, `747738c7...`) com roteiro V19; falta executar em um Windows sem ferramentas de desenvolvimento. [Revalidação 2c81bb4](05-VALIDACAO.md#revalidação-da-campanha-e-reabertura-no-candidato-2c81bb4-2026-12-14) |
| P13 | Investigar divergência ao ampliar AOT | Aberta; candidata retirada | Localizar primeira diferença de WRAM/áudio entre 39 e 55 variantes antes de promover cobertura |
| P14 | Implementar host interativo Rev 1 | Implementado; primeiro teste realizado | Usuário testou as primeiras fases e relatou perda de fluidez na caverna; bateria completa de ações ainda pendente |
| P15 | Corrigir fluidez sem acelerar a simulação | Correção medida e confirmada pelo usuário | Ajuste aceito no teste humano; 40 entradas amostradas, sem validação de campanha completa |
| P16 | Corrigir piscadas pretas em todas as cenas | Correção confirmada pelo usuário | Usuário informou que a tela parou de piscar após 7043b6d |
| P17 | Adaptar imagem e tela cheia ao monitor | Funcionamento confirmado pelo usuário | Aceite após e46f8f1; não estende a cobertura a todos os monitores ou computadores |
| P18 | Localizar menus/fontes e criar piloto PT-BR | Concluída em 2026-12-14 | Ryan aprovou ao vivo o destaque dos três modos e o letreiro APRESENTA no piloto `2c81bb4`. A matriz anterior confirmou os três slots, o fluxo de exclusão em QA e a entrada nos três modos. [Registro do aceite](16-PILOTO-PT-BR.md#aceite-visual-dos-menus-e-da-abertura) |
| P19 | Integrar primeiras falas da Candy | Implementado; prévias aprovadas pelo usuário | Apresentação e instrução incluídas no aceite das oito capturas em 2026-11-06 |
| P20 | Completar falas identificadas da Candy | Concluído no escopo das oito falas e prévias | Redação e leitura aprovadas pelo usuário em 2026-11-06; QA anterior preservado; campanha continua em P10 |
| P21 | Integrar falas identificadas do Funky | Implementado; correção de fonte aceita em relato | Quatro mensagens e restrição do Jumbo Barrel preservadas; correção do ê incluída no aceite da entrega seguinte |
| P22 | Integrar primeiro lote do Cranky e corrigir ê | Aceite em relato do usuário | Usuário confirmou satisfação com a entrega e autorizou as dicas em 2026-11-06; demais condições de gameplay continuam pendentes |
| P23 | Integrar dicas de Kongo Jungle | Concluído em 17/12/2026 com aprovação de Ryan (`45ad98f`) | Cinco fases, pistas e nomes preservados; Ropey Rampage, Barrel Cannon Canyon e Coral Capers ajustadas para preenchimento simétrico e `á`/`é` com altura preservada; revalidação de 27/27 dicas e pranchas visuais aprovadas; conferir [relatório 21](21-DICAS-KONGO-JUNGLE-PT-BR.md) |
| P24 | Integrar dicas de Monkey Mines | Concluído em 17/12/2026 com aprovação de Ryan (`45ad98f`) | Quatro dicas, nomes completos e pistas mantidos; Bouncy Bonanza, Stop & Go Station e Millstone Mayhem ajustadas para preenchimento simétrico e `á` com altura preservada; revalidação de 27/27 dicas e pranchas visuais aprovadas; conferir [relatório 22](22-DICAS-MONKEY-MINES-PT-BR.md) |
| P25 | Integrar dicas de Vine Valley | Concluído em 17/12/2026 com aprovação de Ryan (`45ad98f`) | Grupo identificado em 0x3C01D4–0x3C01E4; três dicas, nomes completos e pistas mantidos; Tree Top Town ajustada para preenchimento simétrico e `ó` com altura preservada; revalidação de 27/27 dicas e pranchas visuais aprovadas; conferir [relatório 23](23-DICAS-VINE-VALLEY-PT-BR.md) |
| P26 | Integrar dicas de Gorilla Glacier | Concluído em 17/12/2026 com aprovação de Ryan (`45ad98f`) | Cinco dicas em 0x3C01A4–0x3C01B4, nomes completos e pistas mantidos; Slipslide Ride corrigida gramaticalmente (`faz você deslizar`) e `á` com altura preservada; revalidação de 27/27 dicas e pranchas visuais aprovadas; conferir [relatório 24](24-DICAS-GORILLA-GLACIER-PT-BR.md) |
| P27 | Integrar dicas de Kremkroc Industries Inc. | Concluído em 17/12/2026 com aprovação de Ryan (`45ad98f`) | Cinco dicas em 0x3C01B4–0x3C01C4, nomes completos, Gnawty e pistas mantidos; Elevator Antics e Trick Track Trek ajustadas para preenchimento simétrico e `á`/`é` com altura preservada; revalidação de 27/27 dicas e pranchas visuais aprovadas; conferir [relatório 25](25-DICAS-KREMKROC-INDUSTRIES-PT-BR.md) |
| P28 | Integrar dicas de Chimp Caverns | Concluído em 17/12/2026 com aprovação de Ryan (`45ad98f`) | Cinco dicas em 0x3C01C4–0x3C01D4, fechando as 27 dicas dos seis mundos; Manic Mincers, Misty Mine, Loopy Lights e Tanked Up Trouble ajustadas (alinhamento simétrico e gramática) com `á`/`é` preservados; revalidação de 27/27 dicas e pranchas visuais aprovadas; conferir [relatório 26](26-DICAS-CHIMP-CAVERNS-PT-BR.md) |
| P29 | Integrar falas de retorno rápido do Cranky | 11 falas conferidas em contexto | Cinco redações ajustadas. As três composições passaram pelas 11 variantes, pela dica seguinte e pela volta ao mapa. [Resultados](27-RETORNO-RAPIDO-CRANKY-PT-BR.md#revisão-em-contexto-no-retorno-à-cabana) |
| P30 | Completar falas identificadas do Funky | Nove revisitas verificadas em contexto | Cinco falas da dupla, duas de Donkey sozinho e duas de Diddy sozinho. Quatro redações ajustadas, treze falas renderizadas no comparador e acesso a Kongo Jungle testado. [Resultados](28-FUNKY-FALAS-COMPLETAS.md#revisão-em-contexto-em-funkys-flights) |
| P31 | Completar saudações do Cranky | 31 variantes conferidas em contexto e 41 textos renderizados | Cinco redações ajustadas. Dez textos ficam fora da tabela normal de saudação da Rev 1 e passaram no comparador individual. [Resultados](29-SAUDACOES-COMPLETAS-CRANKY-PT-BR.md#revisão-em-contexto-na-cabana) |
| P32 | Integrar as 117 falas restantes do Cranky | Concluída | Dicas gerais, despedidas, reclamações e falas finais revisadas. As 16 falas finais apareceram em sete cenários. [Resultados](30-DIALOGOS-CRANKY-PT-BR.md#falas-do-encerramento-em-contexto) |

Não há responsáveis individuais ou prazos atribuídos além do contexto da conversa. Cada execução deve acrescentar resultados ao diagnóstico e ao log.

A meta posterior acordada é PT-BR e abertura direta. A publicação inicial de documentação não conclui os marcos de estabilidade do jogo. Antes de M6, executar a campanha e aceitar a cobertura ampliada; depois revisar a tradução e testar o pacote final. A técnica de tradução e o formato de distribuição ainda serão definidos.

## Riscos técnicos atuais

- Rev 1 tem configuração própria ainda incompleta; muitos caminhos continuam no interpretador de apoio.
- A ampliação de AOT mudou WRAM e áudio; imagem final igual não permite aceitar a candidata.
- A base sem janela ainda não foi comparada com hardware ou referência independente; determinismo não comprova exatidão.
- A v0.0.17 do upstream ainda tem dois erros de ligação nos testes HD em Windows com LLVM MinGW. Esses casos passaram no Ubuntu. [Relatório da P05](05-VALIDACAO.md#suíte-pública-do-upstream)
- O upstream mantém recursos experimentais: ativá-los cedo dificulta separar defeitos da base de mudanças do projeto.
- Evidências iniciais sem log integral têm menor rastreabilidade: novas execuções precisam arquivar comandos e saídas.

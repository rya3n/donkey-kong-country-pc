# Plano de validação

## Aceite final

Em 19/12/2026, Ryan confirmou que o jogo funcionou normalmente em outro computador e nos testes com controles físicos de PS4 e Xbox. Ele aceitou a entrega e encerrou o projeto. A data é a da confirmação.

| Teste | Resultado | Evidência e alcance |
| --- | --- | --- |
| V12 · Controles | Aprovado | Relato de uso com DualShock 4 e Xbox. A reconexão do DualShock 4 por Bluetooth foi confirmada na caverna. A reconexão do Xbox foi verificada em simulação, sem relato específico dessa manobra no aparelho físico. |
| V19 · Outro computador | Aprovado pelo usuário | O jogo funcionou no segundo PC. A versão do Windows, a presença de ferramentas de desenvolvimento, o arquivo utilizado e a repetição de cada passo do roteiro não foram informados. |

A campanha principal, a tradução, o áudio, o salvamento e a reabertura têm registros próprios abaixo. As pendências mencionadas nos ensaios anteriores refletem as datas das respectivas execuções.

## Identidade mínima de uma execução

Registrar sistema operacional e hardware observado; SHA-256 da ROM; commits do projeto e da engine; comando e configuração de build; SHA-256 do executável; proporção de exibição e dimensões do framebuffer; opções gráficas; entrada usada; estado inicial; frames e duração; resultado e caminho dos artefatos.

Um estado inicial pode ser boot limpo ou um snapshot identificado por hash. Não reutilizar um save como evidência sem identificar a versão que o criou. Proteger uma cópia antes de testar persistência ou migração.

## Matriz inicial

| ID | Cenário | Aceitação proposta | Situação |
| --- | --- | --- | --- |
| V01 | Verificar ROM do perfil | Tamanho e SHA-256 exatos | Rev 1 aceita; v1.2 rejeitada no verificador e no host |
| V02 | Gerar e compilar | Comandos terminam com sucesso e executável é identificado | Protótipo Rev 1 compilado com MSVC; identidade no relatório |
| V03 | Testes do build e suíte pública | Resultados completos, sem falhas inexplicadas; skips justificados | CTest do port aprovado na Rev 1 base e no piloto PT-BR. Suíte pública no Ubuntu: 312 contabilizados, 307 aprovados, cinco pulos. Dois erros de ligação delimitados no Windows. [Resultados](#suíte-pública-do-upstream) |
| V04 | Boot, apresentação e menu | Imagem estável e progressão até seleção de jogo | Executado em janela; usuário confirmou a fluidez após a correção |
| V05 | Entrar em Jungle Hijinxs | Roteiro do boot até controle do personagem | Entrada reproduzida e sessão humana realizada; cobertura ampliada em V14 |
| V06 | Movimento e interação | Mover, pular, rolar, resgatar Diddy, trocar e usar barril | Aprovada no roteiro automatizado de um jogador em Jungle Hijinxs na base e no piloto PT-BR. O ensaio verificou rolamento, arremesso do barril DK, resgate, salto de Diddy e troca nos dois sentidos. [Resultados](31-INICIO-CAMPANHA-PT-BR.md#rolamento-barril-dk-e-troca-de-personagem-v06) |
| V07 | Morte e retorno | Ciclo completo sem travamento e com estado coerente | Retorno ao mapa e nova entrada confirmados em Jungle Hijinxs. Reentrada pelo checkpoint confirmada em Croctopus Chase, Torchlight Trouble, Rope Bridge Rumble, Oil Drum Alley, Trick Track Trek, Elevator Antics, Poison Pond, Mine Cart Madness, Blackout Basement, Tanked Up Trouble, Manic Mincers, Misty Mine, Loopy Lights e Platform Perils |
| V08 | Concluir fase e voltar ao mapa | Saída, transição e progressão corretas | Rota principal validada até Gang-Plank Galleon. O chefe final foi derrotado e o jogo voltou à tela de título após os créditos |
| V09 | Áudio e apresentação | Trecho identificado sem cortes persistentes ou defeitos visíveis | Aprovada para Reptile Rumble em movimento e para a transição Cranky → Reptile Rumble no candidato `2c81bb4`. A interrupção antiga ficou restrita ao ensaio original e o DKC-BUG-5 segue em investigação. [Áudio em janela](32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#áudio-em-janela-na-caverna) |
| V10 | Salvamento do jogo | Salvar com Candy, encerrar normalmente e recuperar em novo processo | Validado em Kongo Jungle e Gorilla Glacier, com reabertura em headless e Win32. Em Monkey Mines, o piloto sem janela reabriu na Candy e entrou na arena de Master Necky. [Teste](32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#visitas-de-serviço-em-monkey-mines) |
| V11 | Save state, se incluído no marco | Comparar continuação após load com execução contínua | Não implementado; não faz parte da entrega de SRAM |
| V12 | Controle físico | Ações e reconexão | [Aceite final dos controles de PS4 e Xbox](#aceite-final). [Teste local do DualShock 4](#beta-2-para-windows). |
| V13 | Repetição determinística | Três replays com mesma entrada e hashes dos estados comparados iguais | Aprovada na rota principal do piloto sem janela. Três replays de 254.444 quadros e três reaberturas de 4.801 quadros coincidiram. [Relatório](32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#repetição-determinística-da-rota-principal) |

Salvar com Candy e usar save state são funcionalidades diferentes e exigem testes distintos. Um quicksave bem-sucedido não comprova persistência do progresso do cartucho.

## CTest no Windows

Em 2026-11-22, as configurações Release da Rev 1 base e do piloto PT-BR passaram nos dois alvos do CTest com MSVC 19.44, Ninja 1.12.1, CTest 3.31.6 e Python 3.12.10. Os executáveis de teste foram compilados em diretórios novos, incluindo um caminho com espaços e acentos no piloto.

- `rev1_present` verificou a composição GDI em oito dimensões, a apresentação em 4:3 e preenchimento e 20 ciclos de tela cheia por monitor detectado.
- `rev1_python` executou os 59 testes do port em cada configuração, incluindo os sete testes de persistência com o auxiliar do próprio build.

O comando direto `python -m unittest discover -s tests` também passou com 59 testes. A configuração sem Python registrou apenas `rev1_present` e exibiu o aviso esperado. Com `BUILD_TESTING=OFF`, nenhum teste foi registrado. Logs locais em `evidence/2026-11-22/ctest-win32/`. [Comandos de reprodução](04-AMBIENTE-E-REPRODUCAO.md#testes-do-port-usa-rev-1-no-windows)

## Beta 2 para Windows

Em 18/12/2026, o executável PT-BR x64 de 699.904 bytes foi validado localmente. SHA-256 `1de13a168d9dcb6c622b8403894d22fc40bcbb5c19c270dfca1c72b8a96590a5`.

- Ryan confirmou em Reptile Rumble o direcional, o analógico, os botões e a reconexão do DualShock 4 Bluetooth sem o auxiliar usado no primeiro ensaio. A simulação cobriu os relatórios básico e Bluetooth, diagonais, desconexão, expiração e retorno ao neutro.
- Cinco grupos de testes passaram na base e no PT-BR. A suíte Python final passou em 92 testes. As 298 regiões da tradução reconstruídas coincidiram com os hashes anteriores.
- O salvamento da Candy e a reabertura em perfis isolados coincidiram em imagem, memória e SRAM entre janela e execução sem interface. O backup correspondeu ao save.
- O ZIP extraído iniciou sem argumentos com a ROM própria na mesma pasta, áudio e saves ativos. Foram 478 quadros com alvo de 60,0988 Hz e saída normal. A inspeção das dependências locais não encontrou DLL ausente.
- Em 18/12, faltavam o segundo PC e o Xbox físico. [Aceite registrado em 19/12](#aceite-final). Evidências locais em `evidence/2026-12-18/dualshock-release/`.

## Controle XInput (V12)

Em 2026-11-23, os builds Release da Rev 1 base e do piloto PT-BR no Windows passaram nos três alvos do CTest, incluindo os 59 testes Python por configuração. `rev1_gamepad` simulou ausência de controle, os 12 botões, diagonais e limite da zona morta, retomada após perda de foco, desconexão e reconexão no mesmo slot e em outro slot. Os executáveis importaram `XINPUT9_1_0.dll`. O teste de 600 quadros sem janela repetiu a imagem e o relatório de estado e áudio do build anterior em cada configuração.

Todos os quatro slots consultados pela biblioteca do Windows retornaram `ERROR_DEVICE_NOT_CONNECTED`. Em um ensaio de 17 segundos no piloto Win32 com teclado, iniciado com `--caverna` em um diretório isolado, o host completou 1.022 quadros e encerrou normalmente. A mediana entre apresentações ficou em 16,64 ms e houve sinal nas 1.040 leituras de pico da sessão de áudio.

O teste físico com controle Xbox foi [aceito em 19/12](#aceite-final). Os logs locais estão em `evidence/2026-11-23/xinput/`. [Mapeamento e roteiro com controle físico](11-TESTE-INTERATIVO.md#controle-xinput)

### DualShock 4 por Bluetooth em 18/12/2026

O piloto PT-BR `7c96ee86…` abriu em Reptile Rumble com `--caverna` e sem usar os saves pessoais. O Windows reconheceu o controle como Wireless Controller. As consultas aos quatro slots XInput retornaram 1167. Ryan confirmou que o jogo não respondia diretamente ao controle.

Uma adaptação local de teste com SDL 2.32.10 via pygame leu o DualShock 4 e enviou comandos de teclado apenas à janela do piloto em foco. O registro mostrou direcional, analógico esquerdo, pulo, corrida e retomada após alternar a janela. Ryan confirmou o funcionamento dos comandos solicitados, incluindo pausa. O registro marcou a perda de foco às 16h46min12s, a desconexão às 16h46min17s e a reconexão às 16h46min47s. Ryan confirmou que o personagem parou e voltou a responder. Como a janela já estava sem foco na desconexão, o teste não isolou o efeito de desligar o controle durante o movimento.

A adaptação termina ao fechar a janela. O executável e o ZIP daquele ensaio ainda dependiam do auxiliar para o DualShock 4. A validação de XInput com hardware compatível segue pendente. Evidências privadas em `evidence/2026-12-18/v12-ps4-1643/`.

## Suíte pública do upstream

Em 2026-11-22, a P05 repetiu `python -B -m unittest discover -s tests -v` no DKC1Recomp v0.0.17. A revisão `559bab62596a97e91f389b39cdeb6cda981ab7c9` e os dois submódulos coincidiram com `config/upstream.lock.json`.

No Windows 10 22H2 com MSVC e Python 3.12.10, a repetição confirmou 303 testes contabilizados, dois erros e dez pulos. Os dois erros ocorreram na chamada ao compilador `cc` ausente, em `test_hd_material_cache` e na preparação de `test_hd_preload`. Os testes nativos de fila de temporização e cadência de apresentação passaram.

Com Clang 23.1.6 do LLVM MinGW UCRT, seis testes antes pulados passaram. A suíte no Windows terminou com 303 testes contabilizados, dois erros de ligação e quatro pulos. O LLD encontrou referências a `WsShadow*` e `Dkc1HdEnabled` que as linhas originais de ligação dos dois testes de HD deixam sem definição no Windows. Os quatro pulos abrangem dois testes de Metal, o adaptador de áudio do iOS e uma comparação que exige evidência local do SuperZSNES. Logs da suíte e do linker em `evidence/2026-11-22/p05-upstream/`. [Pacote portátil usado](https://github.com/mstorsjo/llvm-mingw/releases/tag/20261117)

No Ubuntu 24.04 do GitHub Actions, a mesma revisão foi testada com Clang 18.1.3, Python 3.12.3 e os sanitizers configurados para interromper em caso de erro. O cache de materiais e os nove casos de pré-carregamento HD passaram. A suíte terminou com **312 testes contabilizados, 307 aprovados e cinco pulos**. Os dois testes específicos de MSVC passaram no Windows. Dois testes de Metal dependem de macOS e a comparação de SuperZSNES depende do arquivo local `state5`. A suíte própria do port também passou com 59 testes no Windows. [Execução Ubuntu e log](https://github.com/rya3n/donkey-kong-country-pc/actions/runs/45086760504)

## Quando ampliar a cobertura

Depois da primeira entrega, incluir caverna, chuva e cordas, fase vertical, água, bônus, canhões, chefe e transições. Uma alteração em rotina compartilhada exige cobrir os cenários que ela alcança. Registrar os trechos exatos; não declarar compatibilidade com o jogo inteiro com base em uma fase.

Para widescreen, observar separadamente imagem central, margens, streaming, ativação de objetos e regras de gameplay. As exigências completas de promoção do upstream incluem determinismo, entradas limpas, comparação central e matriz de layouts; seguir o `upstream/AGENTS.md` antes de alterar esse código.

## Campanha e progresso real

Roteiro preparado em 2026-11-05 após o aceite dos modos de tela. A [primeira sessão do piloto PT-BR](31-INICIO-CAMPANHA-PT-BR.md) registra a execução de 2026-11-10. Usar o menu normal e identificar o build em cada sessão.

| Passo | O que registrar | Estado |
| --- | --- | --- |
| Ações e retorno | Movimento, troca de personagem, barris, morte, retorno e continuação | Ações da V06 verificadas em Jungle Hijinxs e escalada em Ropey Rampage. Reentrada pelo checkpoint confirmada nos cenários de V07. Em Tanked Up Trouble, o teste também registrou 23 abastecimentos da plataforma, saltos com pneus e retorno ao trilho pelos canhões |
| Progressão | Nome de cada fase concluída, saída, mapa, bônus e entrada seguinte | Rota principal validada até o encerramento. Foram verificadas as duas salas de Jungle Hijinxs, as duas de Ropey Rampage e as três de Reptile Rumble, com recompensas e retorno à fase. Os dois bônus de Barrel Cannon Canyon passaram desde o menu na versão base e no piloto PT-BR. [Sala do TNT](31-INICIO-CAMPANHA-PT-BR.md#segundo-bônus-de-barrel-cannon-canyon-v14) · [Primeiro bônus de Barrel Cannon Canyon](31-INICIO-CAMPANHA-PT-BR.md#primeiro-bônus-de-barrel-cannon-canyon-v14) · [Terceiro bônus de Reptile Rumble](31-INICIO-CAMPANHA-PT-BR.md#terceiro-bônus-de-reptile-rumble-v14) · [Sala dos canhões](31-INICIO-CAMPANHA-PT-BR.md#sala-dos-canhões-de-reptile-rumble-v14) · [Primeiro bônus de Reptile Rumble](31-INICIO-CAMPANHA-PT-BR.md#primeiro-bônus-de-reptile-rumble-v14) · [Bônus de Ropey Rampage](31-INICIO-CAMPANHA-PT-BR.md#salas-de-bônus-de-ropey-rampage-v14) · [Bônus de Jungle Hijinxs](31-INICIO-CAMPANHA-PT-BR.md#primeira-sala-de-bônus-de-jungle-hijinxs-v14) · [Final da campanha](32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#gang-plank-galleon-e-final-da-campanha) |
| Variedade e chefes | Água, chuva, cavernas, cordas, canhões, chefes e transições entre mundos | Chuva, cordas, caverna, água, canhões e carrinho exercitados. Very Gnawty e Master Necky derrotados com transição para o próximo mundo |
| Saves com progresso real | Selecionar o slot, salvar na Candy, fechar normalmente, reabrir e conferir o mesmo arquivo | Confirmado em Kongo Jungle e Gorilla Glacier. Em Gorilla Glacier, o slot 1 voltou com 00:28 e 21%. [Roteiro e evidências](32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#salvamento-da-candy-em-gorilla-glacier) |
| Final da campanha | Chefe final, encerramento/créditos e estado recuperado após reabrir | Dez golpes contra King K. Rool, créditos falsos e reais, retorno automático ao título e carregamento a frio do slot 1 com 00:54 e 34%. Ensaio sem janela. [Relatório e roteiro](32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#gang-plank-galleon-e-final-da-campanha) |

Para cada sessão, anotar versão, fases percorridas, modo de tela e defeitos observados. Testar a persistência em momentos diferentes da progressão; identificar e proteger a cópia do save antes de qualquer teste de migração ou falha. Não substituir o progresso pessoal por fixtures de QA. Percurso principal, bônus e eventuais caminhos não percorridos devem ter sua cobertura indicada separadamente.

Corrigir e repetir qualquer cenário com defeito crítico antes de aceitar V14. O [piloto PT-BR](30-DIALOGOS-CRANKY-PT-BR.md) está em validação. Suporte a controle físico, save states e pacote final continuam em seus próprios marcos.

## Como registrar defeitos

Título com sintoma observável; ROM/build; cenário; passos; comportamento esperado e observado; primeiro frame conhecido; artefatos; reprodução após entrada limpa; hipótese separada de causa comprovada. Um defeito só pode ser chamado de corrigido após repetir o caso e verificar os cenários relacionados.

## Leitura correta dos resultados

Integridade do ZIP verifica o download. Compilação bem-sucedida verifica a produção do binário. Testes de modelos verificam contratos específicos. Execução headless verifica os estados que ela mede. A inspeção da janela e do áudio verifica a experiência visível. São evidências complementares, com limites diferentes.

## Validação da meta final

Estes critérios propostos dão forma verificável à meta de PT-BR e abertura direta, acordada após a documentação inicial:

| ID | Verificação | Aceitação proposta |
| --- | --- | --- |
| V14 | Campanha e estabilidade da base | Percurso completo registrado, com chefes, bônus, transições, mortes, áudio e saves; sem defeitos críticos conhecidos na cobertura aceita |
| V15 | Cobertura da tradução | Inventário de textos e telas conferido contra a versão PT-BR, com exceções explicitadas |
| V16 | Qualidade linguística e visual | Revisão em contexto, acentos corretos, texto legível e sem cortes ou estouros de caixas |
| V17 | Regressão da tradução | Rotas, progressão, áudio e persistência continuam corretos após a localização |
| V18 | Abertura direta | Após a preparação inicial definida, abrir o executável inicia o jogo sem terminal ou nova seleção de ROM. [Ensaio das compilações atuais](#abertura-direta-no-windows-v18) |
| V19 | Pacote de aplicativo | [Aceito em outro PC](#aceite-final). O roteiro previa um Windows sem ferramentas de desenvolvimento. [Preferências e reabertura verificadas no ambiente local](#preferência-de-imagem-no-windows-v19). |

A auditoria V15–V16 confirmou 260 registros localizados e 86 preservados entre os 346 do inventário inicial. O piloto então carregava 242 regiões em memória. As capturas confirmaram rótulos gráficos na abertura, no fim de partida, em fases e nos mapas. [Cobertura e pendências](15-PT-BR.md#cobertura-consolidada-e-pendências)

A tela **FIM DE JOGO** foi conferida após a perda da última vida em Jungle Hijinxs. A versão base e o piloto chegaram ao título com a mesma imagem, memória, dados de save e cadeia de áudio. [Fim de partida](15-PT-BR.md#tela-de-fim-de-partida-em-pt-br)

**APRESENTA** aparece abaixo do logo da Nintendo. As diferenças de imagem ficaram na faixa do letreiro. A animação seguinte, o título, os menus e a chegada a Kongo Jungle coincidiram com o piloto anterior. [Abertura](15-PT-BR.md#abertura-em-pt-br)

A placa **SAÍDA** foi conferida em Jungle Hijinxs e Ropey Rampage. As duas fases voltaram ao mapa com a mesma imagem e o mesmo estado de jogo nas comparações. [Placa de saída](15-PT-BR.md#placa-de-saída-em-pt-br)

O tonel de **Stop & Go Station** alternou entre **SIGA** e **PARE** durante a travessia. A comparação sem janela confirmou o mesmo estado de jogo e os mesmos dados de save em 21 pontos, da entrada na fase à seleção de Millstone Mayhem. [Tonel e limites do teste](15-PT-BR.md#tonel-de-stop--go-station-em-pt-br)

As quatro placas **GRUTAS** passaram na revisão sem janela. Em 12 capturas, o estado e os dados de save coincidiram. Os quatro trechos no mapa geral e a entrada em Jungle Hijinxs também coincidiram visualmente. [Placas nos mapas](15-PT-BR.md#placas-de-cavernas-em-pt-br)

As três placas da mina em Chimp Caverns (**MINA**, **SAÍDA** e **...RADA**) passaram na revisão visual em jogo e na regressão do candidato final em 2026-12-10. [Placas da mina](15-PT-BR.md#placas-da-mina-em-chimp-caverns-em-pt-br)

## Regressão completa do candidato final (2026-12-10)

O candidato final PT-BR (`build/ptbr-pilot/DKC-Rev1-PTBR-Piloto.exe`, SHA-256 `5726316cd13b2797f448a1d0e52a846b8a0ca374d8ee6fb927a5a9b3d609e289`, e `dkc_rev1_headless.exe`, SHA-256 `32523e408bd6d0f4f24c4294e60b43554da82bb270b1965fbdc0aa24a786048c`, compilados com Clang/LLVM MinGW UCRT em `build/qa-saida-clang`) passou por bateria completa de regressão automatizada após a inclusão das placas de Chimp Caverns (`patchset_sha256` `2e013111c15446a28bca6621c7371383bee3bda4098ab8e8a24406f9c31083d9`, 298 regiões):

| Verificação | Escopo e métricas observadas | Resultado |
| --- | --- | --- |
| Suíte Python e CTest | `python -m unittest discover -s tests -v` (75 testes) e `ctest --test-dir build/qa-saida-clang` (`rev1_gamepad`, `rev1_present`, `rev1_python`) | Aprovados (75/75 e 3/3) |
| Auditoria V15 | `check_ptbr_catalog.py` contra manifesto de 298 regiões (260 localizados e 86 preservados de 346 registros) | Aprovada |
| Menus, Candy UI e saves | `verify_ptbr_menu_pilot.py` (6 checkpoints), `verify_ptbr_candy_ui.py` (4.440, 4.800 e 4.936 quadros) e `verify_rev1_saves.py` (Candy save + cold load desktop/headless) | Aprovados |
| Campanha completa (V14/V17) | `campaign-to-ending-title.inputs` por 254.444 quadros (`frame_sha256` `d46db4a8...`, `sram_sha256` `f51056fe...`, 2.048 bytes) | Aprovada |
| Reabertura a frio | `cold-load.inputs` por 4.801 quadros no mesmo perfil; `entrance=22`, `save.srm` e `save.srm.bak` idênticos (`f51056fe...`) | Aprovada |
| Fim de jogo | `game-over-return.inputs` por 12.085 quadros; retorno ao título (`entrance=0`) | Aprovada |
| Inspeção PE portátil | `inspect_windows_executable.ps1` via `llvm-objdump`: x64 GUI, apenas DLLs nativas do Windows e API sets UCRT; zero DLLs externas ou VC++/MinGW | Aprovada |
| Abertura direta portátil (V18/V19 local) | Pasta isolada com espaços e acentos (`Pacote Portátil DKC/`), `PATH` restrito ao sistema, duas sessões sem argumentos (132 e 133 quadros, `audio_device=1`, F6 alternado e persistido em `4:3`, `save.srm` e backup preservados) | Aprovada no host local |

Evidências e logs desta bateria permanecem locais em `evidence/2026-12-10/v16-placas-chimp/` e `evidence/2026-12-10/final-candidate/`.

### Revalidação da campanha e reabertura no candidato `2c81bb4` (2026-12-14)

Após os retoques de legibilidade do menu e da abertura (`2c81bb4`, `patchset_sha256` `b44213004d95455a3b4ab5a7eee55670de87cd8189c6f736e98a8bdc804246c5`, 298 regiões), o candidato atual foi revalidado em perfis de QA isolados no E: (`evidence/2026-12-14/campaign-revalidation/`):

- **Binários e ROM conferidos:** `build/ptbr-pilot/DKC-Rev1-PTBR-Piloto.exe` (`682.496` bytes, SHA-256 `747738c789629b28c000620b2dc91b64ba74cfd447db3ce46a300dbe1aeac9ac`, idêntico à cópia no pacote portátil V19 `evidence/2026-12-10/pacote-v19-pronto/Donkey Kong Country — Edição PT-BR/`), `build/ptbr-pilot/dkc_rev1_headless.exe` (`654.336` bytes, SHA-256 `b394265f30a73b4c6da1f785da53e04a0be65b620d442a5d8d29db17f04b7a07`) e `Donkey Kong Country (USA) (Rev 1).sfc` (`4.194.304` bytes, SHA-256 `df2644d435330192a13768cc1f79c5aa3084a64217a5250c6dd4ffdbe2175be4`).
- **Suíte Python e inspeção PE:** `python -m unittest discover -s tests -v` aprovou os `75` testes (`OK`). `inspect_windows_executable.ps1` confirmou `windows-x64-gui`, apenas DLLs nativas do Windows e API sets UCRT (`unresolved_on_inspection_host=[]`, `visual_cpp_runtime_imports=[]`, `present_beside_executable=[]`).
- **Campanha completa até os créditos e volta ao título (254.444 quadros):** `campaign-to-ending-title.inputs` no `dkc_rev1_headless.exe` concluiu com código `0`, `entrance=0`, `save_enabled=true` e hashes idênticos à referência de `efb522f`: `frame_sha256` `d46db4a861f6a6cb5668836eaa1ba7c5ae28f1fc1f1bd234b415bfe77792dd76`, `wram_sha256` `b09edc72434c65c18d43263887e65fb61ca8c9c1cfaa586569716c1912cd07cc`, `vram_sha256` `e77ba7edfc0e49cc47574a8157c3eb2ff7ec877c9d0920e81e94138675f9c263`, `audio_chain_sha256` `464098f7e46584991c055d3a7723a72fd361af395e8493c81c34119fdfb45ddd` e `save.srm` (`2.048` bytes, SHA-256 `f51056fe02a631c24d6a3224322e3bb131e74e12401f49779d58e6d7be25934c`).
- **Reabertura a frio do save (4.801 quadros):** `cold-load.inputs` foi executada no `dkc_rev1_headless.exe` e no executável desktop `DKC-Rev1-PTBR-Piloto.exe --jungle` (em perfis isolados separados). Ambos retornaram código `0`, `[sram] loaded`, `entrance=22` (Jungle Hijinxs), `save.srm` e `save.srm.bak` preservados com SHA-256 `f51056fe02a631c24d6a3224322e3bb131e74e12401f49779d58e6d7be25934c`, e os mesmos hashes finais (`frame_sha256` `af9dd68ac569249fbf38f762632d2d356ff6157575677f6d9dc661239acfaafd`, `wram_sha256` `e16a97ebdb916fc87b2d0b662b5028f4418097909b874415bc70cbc85ff0e574`).
- **V19 (Windows limpo):** este host continua sendo Windows 10 Pro (`10.0.19045`, build `19045`, `64 bits`) com ferramentas de desenvolvimento e sem `WindowsSandbox.exe`, VirtualBox, VMware ou QEMU; por isso, a V19 permanece **aguardando teste** com o pacote atualizado (`747738c7...`).

### Três dicas revisadas no piloto (2026-12-17)

As três sugestões da conferência de `9f16dc7` foram aplicadas em `localization/pt-BR/cranky-tips-pilot.json` e renderizadas no piloto Windows USA Rev 1. Mudaram apenas os trechos de Orang-utan Gang (`0x3C1565`, 78 bytes), Poison Pond (`0x3C1395`, 82 bytes) e Tanked Up Trouble (`0x3C151F`, 70 bytes). As outras 295 regiões mantiveram seus hashes.

- **Compilação** — `patchset_sha256` `1fbb3b2fdb5c1d8ccc6f02f5117e86cf5157313d6f32a0e6509092ac7d4c6e69`. SHA-256 do piloto com janela `3cee22eb562f1be291a1b64b6f713de5fff3ed542239b3255f7a7909585f1dfc` e do piloto sem janela `999d2ca30549b6b43108b2522c444635841608016d7f620b8671ac7e80fa8e56`.
- **Regressão** — 86 testes Python e 5/5 alvos CTest em cada configuração, base e PT-BR. A auditoria do catálogo confirmou intervalos exatos para os 217 diálogos.
- **Capturas** — `verify_ptbr_candy_pilot.py --character cranky-tips --all-messages` comparou as 27 dicas no quadro 4.350. O áudio digital, a WRAM e os pixels fora do diálogo coincidiram com a base. Em relação à revisão anterior, só as três imagens previstas mudaram. Nas 78 linhas, as margens diferiram em até 3 px, com pelo menos 13 px nas laterais e 4 px livres entre linhas. A leitura das três novas imagens confirmou os acentos e as quebras de linha sem sobreposição.
- **Alcance** — Seleção de mensagens sem janela. A rodada não cobre a execução dos segredos, a escuta nos fones ou uma nova campanha. Em 17/12/2026, Ryan aprovou a tradução das 27 dicas apresentadas na revisão de `45ad98f` (P23–P28). As evidências locais ficam em `evidence/2026-12-17/pt-BR/dicas-finais-1844/`, com `comparar.html` para as três mudanças e `dicas-27/preview.html` para o conjunto.

### Conferência independente das dicas (2026-12-17)

No Windows, com os binários USA Rev 1 identificados abaixo e o código de `5ed8359`, passaram 86 testes Python e 5/5 alvos CTest em cada configuração (base e PT-BR). A nova execução de `verify_ptbr_candy_pilot.py` com `--character cranky-tips --all-messages` reproduziu os resultados anteriores e os 27 PNGs byte a byte. No quadro 4.350 de cada dica, o áudio comparado, a WRAM e a imagem fora do diálogo coincidiram com a base. Essa comparação não avalia a saída de som nos fones.

A contagem de espaços do teste de alinhamento foi complementada pela medição dos pixels brancos em `170 <= y < 212`. Nas 78 linhas, a diferença entre as margens laterais foi de até 3 px, com margem mínima de 13 px e pelo menos 4 px livres entre linhas. A inspeção das pranchas não mostrou cortes ou letras sobrepostas. Os quatro glifos acentuados conservaram o corpo da letra original.

| Fase | Observação ao comparar com o inglês | Sugestão para leitura |
| --- | --- | --- |
| Poison Pond | A pista indica outra rota possível. “Nem sempre é o caminho certo” pode desaconselhar ir à direita. | Ao entrar em Poison Pond, a direita é só uma das rotas até a ponta! |
| Orang-utan Gang | “Barril final abaixo” pode indicar a posição do barril. A pista pede que se acompanhe a descida. | Em Orang-utan Gang, siga o barril final pra baixo e caia na risada! |
| Tanked Up Trouble | A ordem da frase dificulta a leitura da piada com o nome da fase. | De tanque cheio e sem ter aonde ir? Isso é Tanked Up Trouble! |

As duas primeiras redações já existiam antes de `5ed8359`. As sugestões cabem no espaço reservado em teste de codificação em memória. Ainda não foram aplicadas ou renderizadas. Avaliar as três frases antes do aceite de P23–P28 e repetir a captura se houver mudanças. A galeria privada da versão conferida está em `evidence/2026-12-17/pt-BR/revisao-codex-183704/dicas-27/preview.html`.

### Revisão editorial, tipográfica e de alinhamento das 27 dicas (2026-12-17)

Após revisão completa das 27 dicas de fase do Cranky (`P23–P28`), foram corrigidos os glifos acentuados `á`, `é` e `ó` na fonte 2bpp compartilhada (`preserve_body: true` em `localization/pt-BR/candy-pilot.json`), duas falhas gramaticais (`Slipslide Ride` e `Tanked Up Trouble`) e doze desvios de preenchimento assimétrico em `localization/pt-BR/cranky-tips-pilot.json`. A bateria de regressão executada com os binários recompilados em Clang 23.1.6 / LLVM MinGW UCRT (`patchset_sha256` `7d3a16b14dd19f0c5a8f03ff142bcaedfa24139de64a0cf0b07eb5c24bbf17e5`, 298 regiões) aprovou integralmente todas as verificações:

- **Binários e ROM conferidos:** `build/ptbr-pilot/DKC-Rev1-PTBR-Piloto.exe` (`685.568` bytes, SHA-256 `81b712b95e823a8fd6756beb15a85c05722402b1cc645e0c74e665497a98be91`), `build/ptbr-pilot/dkc_rev1_headless.exe` (`655.872` bytes, SHA-256 `2c75cf66315c127412100d2512668e2a27b5779e20534de1754c26bffa57f364`), `build/usa-rev1/dkc_rev1_headless.exe` (`542.720` bytes, SHA-256 `fb675f64a616a566d7144239fdfbfa6197751f3a5c5fb68250cd1deb05997c5b`) e `Donkey Kong Country (USA) (Rev 1).sfc` (`4.194.304` bytes, SHA-256 `df2644d435330192a13768cc1f79c5aa3084a64217a5250c6dd4ffdbe2175be4`).
- **Suíte Python e CTest:** `python -m unittest discover -s tests -v` aprovou `86` testes (`OK`), e `ctest` aprovou `5/5` alvos (`rev1_frame_clock`, `rev1_dsp_key_on`, `rev1_gamepad`, `rev1_present`, `rev1_python`) tanto em `build/qa-p23-p28-ptbr` quanto em `build/qa-p23-p28-base`.
- **27 dicas do Cranky (`P23–P28`) e diálogos compartilhados:** `verify_ptbr_candy_pilot.py` aprovou `27/27` dicas (`cranky-tips`), `3/3` e `8/8` falas da Candy, `13/13` falas do Funky e `5/5` falas de amostra do Cranky (`07a4`, `09bd`, `0a14`, `0c2c`, `2e3b`), com áudio preservado, zero alterações fora da faixa de diálogo (`170 <= y < 212`) e zero bytes alterados na WRAM para Cranky e Funky.
- **Alinhamento, tipografia e sobreposição:** `alignment-check.json` e `font-body-check.json` comprovaram `4/4` glifos com corpo nativo (`pixels[2:]`) preservado e `27/27` dicas com preenchimento estritamente simétrico (`max |L-R| = 3 px` por largura natural de caracteres, zero cortes horizontais e zero sobreposições entre linhas), confirmados na inspeção visual das pranchas e capturas individuais.
- **Menus, Candy UI, saves, catálogo V15 e inspeção PE:** `verify_ptbr_menu_pilot.py` (destaque nos três modos `[[450,0,0],[0,1100,0],[0,0,894]]`), `verify_ptbr_candy_ui.py` (título `4800` na faixa exata e `entrance_and_sram_match=true`), `verify_rev1_saves.py` (save e reabertura a frio idênticos em desktop/headless/disco), `check_ptbr_catalog.py` (`passed=true`, `298` regiões, `217/217` diálogos) e `inspect_windows_executable.ps1` (`windows-x64-gui`, zero DLLs externas ou VC++) passaram.
- **Evidências privadas:** `evidence/2026-12-17/pt-BR/cranky-tips-review/`. O aceite ocorreu na revisão posterior de `45ad98f`.

### Kit de aceite final, revalidação das 27 dicas e pacote V19 (2026-12-10)

Sem alterar nem recompilar os binários validados de `efb522f` (`DKC-Rev1-PTBR-Piloto.exe` SHA-256 `5726316cd13b2797f448a1d0e52a846b8a0ca374d8ee6fb927a5a9b3d609e289` e `dkc_rev1_headless.exe` SHA-256 `32523e408bd6d0f4f24c4294e60b43554da82bb270b1965fbdc0aa24a786048c`), foi preparada e conferida no E: a base de aceite humano e de equipamento:

- **Revalidação das 27 dicas do Cranky (P23–P28):** `verify_ptbr_candy_pilot.py --character cranky-tips --all-messages` passou nos 27 registros dos seis mundos sobre o candidato `efb522f` (`patchset_sha256` `2e013111c15446a28bca6621c7371383bee3bda4098ab8e8a24406f9c31083d9`), com áudio e WRAM integralmente preservados e alterações visuais restritas à faixa de diálogo. A inspeção das pranchas geradas com os 6 menus (P18) e as 27 dicas confirmou acentos (`á`, `é`, `ê`, `ó`, `ã`, `ç`), altura uniforme das letras, quebras de linha, encaixe e destaque amarelo nos três modos.
- **Pacote portátil V19 para Windows limpo:** preparada a pasta gravável com espaços e acentos `evidence/2026-12-10/pacote-v19-pronto/Donkey Kong Country — Edição PT-BR/` contendo exclusivamente `DKC-Rev1-PTBR-Piloto.exe` e `Donkey Kong Country (USA) (Rev 1).sfc` (SHA-256 `df2644d435330192a13768cc1f79c5aa3084a64217a5250c6dd4ffdbe2175be4`, 4.194.304 bytes), acompanhada de `ROTEIRO-V19-WINDOWS-LIMPO.md`. O host de desenvolvimento atual roda Windows 10 Pro (build `19045`, x64) com ferramentas instaladas e sem Windows Sandbox; por isso, a V19 segue **aguardando teste** em Windows limpo.
- **Kit isolado de aceite ao vivo e escuta (P18, V09/V17 e V12):** preparado em `evidence/2026-12-10/aceite-humano/` com a galeria HTML consolidada (`revisao-ptbr-p18-p23-p28.html`), dois perfis portáteis de QA (`QA-1-Menus-Limpo` para boot limpo e `QA-2-Audio-Cranky-Caverna-Candy` com cópia protegida do save de campanha `f51056fe...`), smoke test do atalho `--candy` em perfil isolado (`QA-3-Audio-Candy-Direto`, 120 quadros com `audio_device=1`, `saves_enabled=1` e `desktop_exit=0`) e quatro atalhos `.cmd` para conferência humana dos menus, escuta de Cranky -> caverna (V09), escuta do save na Candy -> mapa (V17) e controle físico XInput (`--caverna`, V12). A sonda `XInputGetState` nos quatro slots retornou `ERROR_DEVICE_NOT_CONNECTED` (`1167`), mantendo a V12 aguardando controle físico.

### Aceite visual dos menus e da abertura (P18)

Em 2026-12-14, Ryan aprovou o destaque nos três modos e o letreiro **APRESENTA** no executável corrigido (`2c81bb4`). O jogo abriu em janela no perfil `QA-1-Menus-Limpo` para o teste. [Registro do aceite](16-PILOTO-PT-BR.md#aceite-visual-dos-menus-e-da-abertura)

Ryan aprovou a [escuta da Candy e da volta ao mapa](33-AUDITORIA-DE-AUDIO.md#escuta-da-candy) em 17/12/2026 (V17, DKC-BUG-7).

Ryan aprovou a [escuta dos saltos e do primeiro bônus](33-AUDITORIA-DE-AUDIO.md#escuta-em-jungle-hijinxs) de Jungle Hijinxs em 17/12/2026, incluindo a entrada e a saída da sala. DKC-BUG-8 resolvido no piloto PT-BR `7c96ee86…`.

### Pendências que exigem verificação humana ou ambiente limpo

- **V19 (ambiente limpo):** executar o roteiro abaixo em um computador Windows sem ferramentas de desenvolvimento instaladas.
- **V12 (equipamento físico):** testar ações, perda de foco e reconexão com controle físico XInput.


Na V16, o título **SALVAR COM A CANDY** passou na revisão em tela. O teste confirmou que a alteração visual ficou na faixa do título, que a volta ao mapa e os saves coincidiram e que a reabertura a frio funcionou. A diferença digital de áudio da V17 após confirmar o slot ficou igual à medida no piloto anterior. [Teste e limites](15-PT-BR.md#título-integrado-no-piloto)

Os sete registros dos créditos do navio passaram na revisão em jogo. A rolagem preservou a posição das atribuições, e a luta retomou até o encerramento com o mesmo save final. [Créditos do navio](15-PT-BR.md#créditos-do-navio-em-pt-br)

Os 25 registros dos créditos reais também passaram. O teste encontrou todos os rótulos traduzidos no buffer de sprites, confirmou o desenho do **ã**, a posição das linhas de atribuição, o retorno ao título e o mesmo save final. O teste retomou um estado isolado no fim da luta. [Créditos reais](15-PT-BR.md#créditos-reais-em-pt-br)

A revisão da apresentação do elenco conferiu os 47 registros em jogo. Os sete títulos e quatro falas apareceram completos e os 36 nomes coincidiram em grafia, ordem e posição. O trecho comparado retomou um estado de QA e confirmou a rolagem dos créditos seguintes, o retorno ao título e o mesmo save final. [Apresentação do elenco](15-PT-BR.md#apresentação-do-elenco-em-pt-br)

Na seleção de jogadores, o brilho acompanha os três modos em PT-BR. A revisão também conferiu os três slots, a exclusão em perfil isolado e a entrada em Kongo Jungle em cada modo. [Validação dos menus](16-PILOTO-PT-BR.md#revisão-da-seleção-de-jogo-e-de-jogadores)

As nove revisitas do Funky foram conferidas com seleção normal do jogo. O ensaio cobriu a dupla, Donkey sozinho e Diddy sozinho em Funky's Flights de Monkey Mines, com viagem a Kongo Jungle para cada composição. [Revisitas do Funky](28-FUNKY-FALAS-COMPLETAS.md#revisão-em-contexto-em-funkys-flights)

A revisão das saudações do Cranky separou a seleção normal de 31 variantes na cabana da renderização individual dos 41 textos do catálogo. A saudação comum a Diddy sozinho e à dupla foi ajustada para as duas situações. [Saudações do Cranky](29-SAUDACOES-COMPLETAS-CRANKY-PT-BR.md#revisão-em-contexto-na-cabana)

Nos retornos à cabana, as 11 falas apareceram para Diddy, Donkey e a dupla. A revisão conferiu 33 entradas, a passagem para uma dica e o retorno ao mapa. [Retornos do Cranky](27-RETORNO-RAPIDO-CRANKY-PT-BR.md#revisão-em-contexto-no-retorno-à-cabana)

As 31 dicas gerais da tabela normal apareceram na sequência da cabana. O comparador conferiu os 32 textos catalogados, incluindo a dica de Gnawty, que fica fora da tabela normal. [Dicas gerais do Cranky](30-DIALOGOS-CRANKY-PT-BR.md#dicas-gerais-em-contexto-na-cabana)

As 31 despedidas da tabela normal apareceram após a dica geral. Os 32 textos passaram no comparador, e a saída automática e a saída com Start voltaram ao mapa. [Despedidas do Cranky](30-DIALOGOS-CRANKY-PT-BR.md#despedidas-em-contexto-na-cabana)

As 37 reclamações apareceram em sete visitas de Diddy à cabana, com avanço automático das falas. Duas amostras passaram com Donkey e duas com a dupla em revisita. O ensaio confirmou a passagem para a dica de fase e o retorno ao mapa. As 37 falas também passaram no comparador. [Reclamações do Cranky](30-DIALOGOS-CRANKY-PT-BR.md#reclamações-em-contexto-na-cabana)

As 16 falas finais apareceram em sete cenários de encerramento. A rota de campanha retomou a vitória de um jogador com 34% e passou pelo depósito, pelo elenco e pelos créditos até o título. As variantes cooperativa, de 101% e de classificação competitiva usaram estados de QA preparados antes da cena. [Falas do encerramento](30-DIALOGOS-CRANKY-PT-BR.md#falas-do-encerramento-em-contexto)

A V17 comparou 6.500 quadros de PCM no ensaio da Candy. Na volta ao mapa, o deslocamento ficou entre 0,62 e 1,25 ms nas janelas medidas. Nenhum quadro ficou silencioso em apenas um build. O aceite da volta ao mapa aguarda a escuta com entrada normal na Candy. [Medição](32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#diferença-digital-após-salvar-na-candy-v17)

A preparação inicial, se necessária, deve ser testada separadamente da abertura habitual. A validação do pacote final precisa acontecer na configuração exata que será usada pelo jogador.

## Abertura direta no Windows (V18)

Em 2026-11-23, os executáveis Windows GUI x64 da Rev 1 base e do piloto PT-BR foram iniciados sem argumentos e com diretório de trabalho diferente da pasta do executável. Cada combinação de build e estrutura foi iniciada duas vezes, totalizando oito execuções. A primeira abriu o áudio, processou entre 65 e 66 quadros e encerrou normalmente. A segunda carregou um save de QA e confirmou que o arquivo de 2.048 bytes e seu backup continuaram idênticos. As pastas de teste usaram espaços e acentos.

| Estrutura testada | ROM encontrada | Perfil de save |
| --- | --- | --- |
| Cópia da árvore de trabalho com executável em `build/` | Raiz da cópia, dois níveis acima do executável | `data/` na raiz da cópia |
| Pasta portátil preparada | Mesmo diretório do executável | `data/` ao lado do executável |

Os builds passaram nos três alvos do CTest, com 65 testes Python por configuração. A inspeção dos executáveis listou apenas bibliotecas do sistema Windows como dependências diretas. A resolução de caminhos usa a API PathCch. [Documentação da Microsoft](https://learn.microsoft.com/en-us/windows/win32/api/pathcch/nf-pathcch-pathcchremovefilespec)

Os perfis e logs do ensaio ficam em `evidence/2026-11-23/v18-abertura/`. A V18 foi verificada nestas compilações locais. A abertura e o progresso precisam ser repetidos no pacote final em um Windows sem ferramentas de desenvolvimento na V19.

## Preferência de imagem no Windows (V19)

Em 2026-11-23, a versão base e o piloto PT-BR recuperaram a escolha entre Preencher e 4:3. O ensaio executou 16 sessões normais, combinando os dois builds com a estrutura do projeto e uma pasta portátil, com espaços e acentos. O arquivo de preferência só foi atualizado nas sessões em que o modo mudou. O save de QA e o backup permaneceram idênticos.

Três ensaios adicionais verificaram a abertura em Preencher com arquivo inválido, a preservação do valor anterior quando a substituição do arquivo foi bloqueada e o isolamento de `--jungle`. Os executáveis de teste foram iniciados com apenas pastas do Windows no `PATH`. O computador de teste tem ferramentas de desenvolvimento instaladas. Os três alvos do CTest passaram nos dois builds, com 65 testes Python por configuração. Evidências em `evidence/2026-11-23/v19-preferencias/`. O ensaio do pacote final em Windows sem ferramentas de desenvolvimento segue na V19.

## Inspeção do executável portátil (V19)

Em 2026-11-23, as cópias portáteis do [ensaio de preferências](#preferência-de-imagem-no-windows-v19) foram comparadas pelo SHA-256 com os executáveis da pasta de build. A Rev 1 base tem 605.184 bytes e o piloto PT-BR tem 667.136 bytes. Ambos são PE x64 com subsistema gráfico e listaram as mesmas sete importações diretas.

Seis bibliotecas estavam presentes no diretório de sistema do Windows desse computador. A sétima, `api-ms-win-core-path-l1-1-0.dll`, é um contrato resolvido pelo carregador do sistema. O relatório encontrou zero DLLs ao lado dos executáveis e zero importações diretas do redistribuível do Visual C++. Essa inspeção registra as dependências do binário no computador de build. [DUMPBIN /DEPENDENTS](https://learn.microsoft.com/en-us/cpp/build/reference/dependents?view=msvc-170) · [Carregamento de API sets](https://learn.microsoft.com/en-us/windows/win32/apiindex/api-set-loader-operation)

No PowerShell de desenvolvedor x64, use o script na raiz do projeto. Passe `-ExpectedSha256` para conferir uma cópia contra o hash de referência. Se o DUMPBIN estiver fora do `PATH`, informe o caminho instalado com `-Dumpbin`.

```powershell
.\scripts\inspect_windows_executable.ps1 -Executable '.\build\ptbr-pilot\DKC-Rev1-PTBR-Piloto.exe'
```

O script foi testado em PowerShell 7. Rejeitou um executável de console, um arquivo truncado e uma divergência de hash. Relatórios locais em `evidence/2026-11-23/v19-pacote/`.

### Pacote portátil de 18/12/2026

**Aprovado no computador de desenvolvimento. V19 aguarda outro PC.** O [empacotador](11-TESTE-INTERATIVO.md#preparar-uma-cópia-portátil-pt-br) usou o executável de `9a68573` com o áudio aprovado em `41c1384` e o conjunto de traduções `1fbb3b2f…`. O pacote anterior `747738c7…` continua como registro histórico.

| Artefato local | SHA-256 |
| --- | --- |
| Donkey Kong Country.exe | `7c96ee86bccddd0ecfc5544f9f6116af3d42fea7cd491da980429517a2e14820` |
| DKC-PT-BR-teste-7c96ee86.zip | `20a8d856805e86c9aa0da8a45a422a90d6a91bf1443181f4c397a187f5cf953c` |

- A inspeção identificou um aplicativo gráfico x64, sem DLLs auxiliares na pasta, importações diretas do redistribuível do Visual C++ ou dependências pendentes no host.
- O ZIP extraído continha apenas o executável e o guia. Após adicionar a ROM local Rev 1, duas sessões automatizadas sem argumentos abriram com diretório de trabalho externo e `PATH` restrito ao Windows. A ROM foi encontrada ao lado do executável. O áudio abriu nas duas sessões, que encerraram normalmente com 179 e 151 quadros. A escolha de 4:3 por F6 persistiu.
- O teste de gravação da Candy em perfil isolado e a reabertura em processos novos produziram a mesma SRAM no disco, no aplicativo e na versão sem janela. Antes da segunda sessão portátil, inserimos o save de teste no perfil novo. O aplicativo o carregou e manteve o arquivo e o backup idênticos, com 2.048 bytes cada. O teste em outro PC ainda deve percorrer o salvamento pelo menu.
- Passaram os 92 testes Python, incluindo conteúdo do ZIP, rejeição de arquivos divergentes e preservação da pasta existente. Evidências privadas em `evidence/2026-12-18/v19-7c96ee86/`.

### Ensaio do pacote em Windows sem ferramentas de desenvolvimento

1. Registrar versão, build e arquitetura do Windows. Conferir o SHA-256 do executável entregue com `Get-FileHash -LiteralPath 'CAMINHO_DO_EXECUTAVEL' -Algorithm SHA256` e comparar com o relatório da compilação escolhida para o pacote.
2. Preparar uma pasta de QA gravável com espaços e acentos. Usar a ROM local USA Rev 1 ao lado do executável, conforme o [guia de abertura direta](11-TESTE-INTERATIVO.md#abrir-direto-pelo-executável). A pasta de teste deve ter um perfil novo.
3. Abrir o executável pelo Explorador. Conferir abertura sem terminal ou seletor de ROM, chegada ao menu, áudio durante a partida, comandos de teclado e troca de proporção com F6.
4. Jogar até salvar na Candy e fechar normalmente. Reabrir pelo Explorador, retomar o slot salvo e conferir a proporção escolhida. Conferir o `save.srm` e o backup em `data/<perfil>/saves/`.
5. Registrar o hash testado, o caminho de instalação, o resultado de cada etapa, a localização recuperada e eventuais falhas.

O ensaio final segue pendente. A inspeção local complementa os testes da V18 e da preferência de imagem. A aceitação da V19 exige execução no Windows de destino com o pacote final identificado.

# Log de atualizações

As datas deste histórico usam o fuso America/Sao_Paulo. As entradas mais recentes ficam no início. Este log registra o nosso projeto; as versões do DKC1Recomp são identificadas como versões de terceiros.

## 2026-12-19 — Projeto concluído

- Ryan confirmou o funcionamento em outro computador e com os controles físicos de PS4 e Xbox. [V12 e V19 encerradas por aceite do usuário](docs/05-VALIDACAO.md#aceite-final).
- A entrega para Windows em PT-BR foi aceita. O link de download agora aponta para o ZIP verificado da v0.1.0-beta.2. Os hashes publicados identificam o ZIP e o executável dentro dele.

## 2026-12-18 — [v0.1.0-beta.2](https://github.com/rya3n/donkey-kong-country-pc/releases/tag/v0.1.0-beta.2) · Windows x64

- Executável portátil em PT-BR e ZIP com guia e licenças. Cada jogador fornece a ROM USA Rev 1.
- Suporte direto ao DualShock 4. Ryan confirmou os comandos e a reconexão por Bluetooth na caverna.
- A tradução aplica apenas os bytes alterados. [Testes da beta](docs/05-VALIDACAO.md#beta-2-para-windows) incluíram as 298 regiões, abertura do ZIP e reabertura do save da Candy. Xbox físico e outro PC seguem pendentes.

## 2026-12-18 — Teste de controle de PS4 por Bluetooth

- Ryan confirmou os comandos em Reptile Rumble com um DualShock 4 e uma adaptação temporária para a janela de teste. O [teste físico de XInput](docs/05-VALIDACAO.md#controle-xinput-v12) continua pendente. O pacote portátil permanece inalterado.

## 2026-12-18 — Pacote portátil PT-BR para teste em outro PC

- O [empacotador](scripts/package_ptbr.py) separa a cópia local do ZIP de teste. O ZIP contém apenas o executável aprovado e o guia de uso. Cada jogador utiliza sua própria ROM USA Rev 1.
- Testados o áudio ativo na abertura, a localização automática da ROM, a preferência de imagem e a leitura do save da Candy. O [ensaio local](docs/05-VALIDACAO.md#pacote-portátil-de-18122026) passou. V19 aguarda o teste em outro computador.

## 2026-12-17 — Áudio aprovado em Jungle Hijinxs

- Ryan confirmou que os saltos e a entrada e saída do primeiro bônus soaram bem no piloto PT-BR de `9a68573`. [DKC-BUG-8 resolvido](docs/33-AUDITORIA-DE-AUDIO.md#escuta-em-jungle-hijinxs).

## 2026-12-17 — Revisão das medições de aterrissagem e bônus

- A [conferência de DKC-BUG-8](docs/33-AUDITORIA-DE-AUDIO.md#conferência-da-revisão-9a68573) reproduziu os estados finais dos dois percursos. Nas gravações, o início do efeito de aterrissagem adiantou cerca de 51 ms no áudio gerado e de 32 a 42 ms na captura do Windows. A escuta posterior está registrada acima.

## 2026-12-17 — Diagnóstico independente e correção da sincronia sonora dos saltos (DKC-BUG-8)

- Identificado o evento original dos saltos em Jungle Hijinxs (SFX `$64`, aterrissagem de Donkey Kong na Voz 5, sem som na decolagem) e comparado contra `bsnes-mercury v094 (Accuracy)` e `Snes9x 1.63`. O +1 quadro do salto curto e os ~32–47 ms iniciais do SPC700 coincidem com o SNES original; o atraso extra de ~52,1 ms no PCM gerado vinha do alvo assíncrono `RTL_AUDIO_TARGET_NATIVES = 2136u` no ring do S-DSP de `RtlRenderAudio`.
- Adicionado [cmake/Rev1Audio.cmake](cmake/Rev1Audio.cmake) (`RTL_AUDIO_TARGET_NATIVES = 560u` na cópia de compilação, mantendo `upstream/`, os 60,0988 Hz e os 4 blocos de reserva WinMM intactos) e os testes contratuais em [tests/test_rev1_audio_ring.py](tests/test_rev1_audio_ring.py). Os saltos passaram para os mesmos quadros do `bsnes-mercury` (`f = 131/251/371/491` nos longos e `f = 125` no curto, `-50,7 ms` no PCM gerado), e o primeiro bônus manteve continuidade integral solo e sob carga concorrente (`0` impulsos e `0` silêncios abruptos).
- Revalidada a regressão completa (89/89 testes Python, 5/5 CTest na base e PT-BR, 27/27 dicas do Cranky idênticas byte a byte a `45ad98f`, menus, Candy UI, saves e inspeção PE). A escuta humana dos saltos e do primeiro bônus segue pendente. [Diagnóstico e medições](docs/33-AUDITORIA-DE-AUDIO.md#investigação-independente-e-correção-do-buffer-síncrono)

## 2026-12-17 — Aceite das 27 dicas do Cranky

- Ryan aprovou a tradução das 27 dicas de fase na revisão de `45ad98f`. As etapas P23–P28 estão concluídas. [Registro da validação](docs/05-VALIDACAO.md#três-dicas-revisadas-no-piloto-2026-12-17)

## 2026-12-17 — Três pistas do Cranky no piloto PT-BR

- Em *Poison Pond*, Cranky indica que existe outra rota. Em *Orang-utan Gang*, ele orienta o jogador a acompanhar a descida do barril. Em *Tanked Up Trouble*, o nome da fase fecha a piada sobre o tanque cheio.
- As 27 dicas passaram na verificação automática. As outras 24 imagens permaneceram idênticas. O aceite posterior está registrado acima. [Resultados e limites](docs/05-VALIDACAO.md#três-dicas-revisadas-no-piloto-2026-12-17)

## 2026-12-17 — Conferência independente das dicas do Cranky

- Reproduzidos os 27 resultados e as 27 capturas de `5ed8359`. Os 86 testes Python e os cinco alvos CTest de cada versão passaram. A [revisão de leitura](docs/05-VALIDACAO.md#conferência-independente-das-dicas-2026-12-17) registra uma ressalva de sentido e duas sugestões de redação para avaliar antes do aceite visual. O executável e as traduções permanecem iguais.

## 2026-12-17 — Revisão das 27 dicas do Cranky e altura dos acentos

- Revisadas todas as 27 dicas de fase do Cranky (`P23–P28`) quanto à tradução PT-BR, fidelidade às pistas, gramática, acentuação, legibilidade, alinhamento, tamanho das letras e ausência de sobreposição.
- Ativado `preserve_body: true` para `á`, `é` e `ó` na fonte 2bpp compartilhada (`localization/pt-BR/candy-pilot.json`), preservando todas as linhas do corpo nativo (`pixels[2:]`), corrigindo o encolhimento de `á`/`ó` e eliminando o colapso do traço inferior de `é`.
- Ajustadas 14 dicas em `localization/pt-BR/cranky-tips-pilot.json` (correções gramaticais em *Slipslide Ride* e *Tanked Up Trouble* e redações simétricas em 12 dicas antes deslocadas à esquerda), alcançando preenchimento 100% simétrico nas 27 dicas (`max |L-R| = 3 px`) com zero bytes alterados na WRAM e preservação integral de nomes próprios e pistas.
- Revalidada a bateria completa no piloto recompilado (`patchset_sha256` `7d3a16b1...`): 86 testes Python, 5/5 alvos CTest (base e PT-BR), 27/27 dicas do Cranky, regressão da Candy (`3/3` e `8/8`), Funky (`13/13`), amostra do Cranky (`5/5`), menus, Candy UI, saves em QA isolado, auditoria V15 (`298` regiões) e inspeção PE. O aceite visual humano das 27 dicas por Ryan permanece pendente. [Relatório de validação](docs/05-VALIDACAO.md#revisão-editorial-tipográfica-e-de-alinhamento-das-27-dicas-2026-12-17)

## 2026-12-17 — Medição dos saltos e do bônus

A [verificação digital](docs/33-AUDITORIA-DE-AUDIO.md#saltos-e-primeiro-bônus) não detectou cortes no primeiro bônus ou em cinco saltos. O intervalo entre a aterrissagem estimada e o efeito sonoro segue em investigação.

## 2026-12-17 — Áudio da Candy aprovado

Ryan salvou na Candy e voltou ao mapa sem ouvir estalos na cópia de teste de `c0922ec`. A [escuta da Candy](docs/33-AUDITORIA-DE-AUDIO.md#escuta-da-candy) passou. Faltam a sincronia dos saltos e a escuta do primeiro bônus de Jungle Hijinxs.

## 2026-12-16 — Continuidade do som na Candy e no primeiro bônus

- O Windows mantém a cadência alvo de 60,0988 Hz e evita esperar um período extra quando um quadro atrasa. A reserva de áudio passou de dois para quatro quadros, com acréscimo nominal de 33,3 ms.
- A gravação da Candy ocorre em segundo plano. Ao fechar, o jogo espera a escrita pendente. O backup e a proteção contra gravações simultâneas foram preservados.
- Os [testes de DKC-BUG-8](docs/33-AUDITORIA-DE-AUDIO.md#validação-da-correção) passaram com e sem carga concorrente. A escuta no equipamento do jogador está pendente. A beta publicada permanece inalterada.

## 2026-12-16 — Revisão de áudio da beta

- A [auditoria de áudio](docs/33-AUDITORIA-DE-AUDIO.md) cobriu a campanha até o título, nove bônus, Candy e fim de partida. O save reabriu em um processo novo.
- A saída do Windows ainda apresentou pausas no bônus e na visita à Candy (DKC-BUG-8). O teste de relógio ficou restrito a cópias de diagnóstico.
- O [analisador de capturas](scripts/audit_pcm.py) confere a integridade do áudio e localiza trechos para escuta. A beta publicada continua inalterada.

## [v0.1.0-beta.1](https://github.com/rya3n/donkey-kong-country-pc/releases/tag/v0.1.0-beta.1) — 2026-12-15

Primeira prévia pública do port para Windows x64. Inclui o código, os scripts de compilação e a documentação. Para jogar, é necessário compilar com a própria ROM USA v1.1 (Rev 1). [Como testar](README.md#como-jogar)

- O piloto reúne 217 diálogos em PT-BR, menus, placas, elenco e créditos. O jogador pode salvar na Candy e continuar após reabrir o jogo.
- A rota principal chegou aos créditos e voltou ao título na revisão anterior. Com o áudio corrigido, os primeiros 15.500 quadros preservaram imagem e memória finais. A escuta da cópia de teste foi aprovada.
- Restam a leitura das 27 dicas do Cranky, a escuta da volta ao mapa na Candy, o controle XInput físico e o teste do pacote em Windows limpo. [Plano de validação](docs/05-VALIDACAO.md)

## 2026-12-15 — Estalos na troca de notas e no início da reprodução

- O motor descarta a última amostra da nota anterior ao iniciar outra no mesmo canal. A saída do Windows acumula dois quadros de reserva ao abrir ou reiniciar, cerca de 33 ms. A cadência permanece em 60,0988 Hz.
- A abertura e Jungle Hijinxs passaram na comparação digital da cópia de teste. Ryan aprovou o áudio da cópia de teste. [Medições e limites](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#estalos-na-troca-de-notas)

## 2026-12-15 — Suavização da abertura e retomada do áudio em avaliação

- Aplicada uma entrada gradual de cerca de 5 ms quando a saída de áudio abre ou reinicia, para reduzir estalos. A medição na Candy e na abertura confirmou a rampa. O teste de gravação e reabertura da Candy passou. A escuta da versão de avaliação permanece pendente. [Medições](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#estalos-na-abertura-e-na-seleção-de-modo)

## 2026-12-14 — Áudio do Cranky aprovado e abertura da Candy em investigação

- Ryan aprovou a escuta da transição do Cranky até Reptile Rumble. Na Candy, relatou estalo desde o início do teste pelo atalho. Foi preparado um perfil que chega à Candy pelo menu normal para comparar a entrada e ouvir a volta ao mapa. [Diagnóstico da abertura](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#estalo-ao-abrir-a-candy-pelo-atalho-de-teste)

## 2026-12-14 — Aceite visual dos menus e da abertura em PT-BR

- Ryan aprovou em janela o destaque dos três modos de seleção de jogadores e o letreiro **APRESENTA** no candidato `2c81bb4`. O P18 foi concluído. [Registro do aceite](docs/16-PILOTO-PT-BR.md#aceite-visual-dos-menus-e-da-abertura)

## 2026-12-14 — Legibilidade da seleção de jogadores e da abertura

- O brilho da opção ativa acompanha o traço principal das letras nos três modos, sem acender a sombra deslocada.
- O letreiro **APRESENTA** ganhou traços mais firmes, espaçamento maior e sombra discreta. [Validação dos retoques](docs/16-PILOTO-PT-BR.md#retoques-de-legibilidade-de-14-de-dezembro)
- Revalidadas no candidato `2c81bb4` (`DKC-Rev1-PTBR-Piloto.exe` SHA-256 `747738c789629b28c000620b2dc91b64ba74cfd447db3ce46a300dbe1aeac9ac`) a campanha completa de 254.444 quadros até os créditos e título, a reabertura a frio do save (`4.801` quadros no runner headless e no executável Win32 GUI com `save.srm` e `save.srm.bak` preservados), a inspeção PE portátil e os 75 testes Python; a V19 com o pacote atualizado permanece aguardando execução em Windows limpo. [Revalidação 2c81bb4](docs/05-VALIDACAO.md#revalidação-da-campanha-e-reabertura-no-candidato-2c81bb4-2026-12-14)

## 2026-12-10 — Kit de aceite final, revalidação das 27 dicas e pacote V19

- Revalidadas as 27 dicas de fase do Cranky (`P23–P28`) sobre o candidato final `efb522f` (`DKC-Rev1-PTBR-Piloto.exe` SHA-256 `5726316cd13b2797f448a1d0e52a846b8a0ca374d8ee6fb927a5a9b3d609e289`) sem alterar binários, com áudio, WRAM e pixels fora do diálogo preservados.
- Preparado o kit isolado de aceite humano no E: (`evidence/2026-12-10/aceite-humano/`) com galeria consolidada dos menus (P18) e das 27 dicas (P23–P28), pranchas inspecionadas em contexto e atalhos curtos para escuta em janela (V09 Cranky -> caverna e V17 Candy save -> mapa) e controle físico XInput (V12; sonda local confirmou ausência de controle nos quatro slots).
- Preparado o pacote portátil exato da V19 (`evidence/2026-12-10/pacote-v19-pronto/Donkey Kong Country — Edição PT-BR/`) com roteiro dedicado para execução em Windows sem ferramentas de desenvolvimento. Atualizado o resumo de cobertura PT-BR no `README.md`. [Regressão e kit de aceite](docs/05-VALIDACAO.md#kit-de-aceite-final-revalidação-das-27-dicas-e-pacote-v19-2026-12-10)

## 2026-12-10 — Placas de Chimp Caverns em PT-BR e regressão do candidato final

- Localizadas as três placas fixas ao redor da mina em Chimp Caverns (**MINA**, **SAÍDA** com acento no Í e **...RADA**), mantendo os nomes próprios e o estado de jogo intactos nos quatro mapas conferidos. [Resultado](docs/15-PT-BR.md#placas-da-mina-em-chimp-caverns-em-pt-br)
- Atualizado `scripts/inspect_windows_executable.ps1` com suporte opcional a `-Objdump` / fallback para `llvm-objdump` além de `dumpbin`.
- Concluída a regressão completa do candidato final PT-BR (`DKC-Rev1-PTBR-Piloto.exe` SHA-256 `5726316cd13b2797f448a1d0e52a846b8a0ca374d8ee6fb927a5a9b3d609e289`): 75 testes Python, 3 alvos CTest, auditoria V15 (298 regiões), verificadores de menus/Candy/saves, campanha de 254.444 quadros, reabertura a frio (4.801 quadros), fim de partida (12.085 quadros), inspeção PE portátil e abertura direta em pasta portátil com espaços, acentos e `PATH` restrito ao sistema. [Regressão final](docs/05-VALIDACAO.md#regressão-completa-do-candidato-final-2026-12-10)

## 2026-11-30 — Placas de cavernas em PT-BR

- As placas **Caves** exibem **GRUTAS** em Kongo Jungle, Gorilla Glacier, Kremkroc Industries Inc. e Chimp Caverns. Os quatro mapas foram conferidos no piloto. [Resultado](docs/15-PT-BR.md#placas-de-cavernas-em-pt-br)

## 2026-11-29 — Tonel de Stop & Go Station em PT-BR

- O tonel mostra **PARE** em vermelho e **SIGA** em verde. O replay confirmou a troca após o acionamento, a travessia e a volta ao mapa. [Resultado](docs/15-PT-BR.md#tonel-de-stop--go-station-em-pt-br)

## 2026-11-29 — Placa de saída em PT-BR

- A placa das fases exibe **SAÍDA**. A leitura e a volta ao mapa foram verificadas em Jungle Hijinxs e Ropey Rampage. [Resultado](docs/15-PT-BR.md#placa-de-saída-em-pt-br)

## 2026-11-28 — Abertura em PT-BR

- O piloto exibe **APRESENTA** abaixo do logo da Nintendo. A comparação confirmou a faixa do letreiro e a passagem da abertura pelos menus até Kongo Jungle. [Resultado](docs/15-PT-BR.md#abertura-em-pt-br)

## 2026-11-28 — Fim de partida em PT-BR

- O piloto exibe **FIM DE JOGO** quando acabam as vidas. A validação repetiu a perda da última vida em Jungle Hijinxs e a volta ao título. [Resultado e roteiro](docs/15-PT-BR.md#tela-de-fim-de-partida-em-pt-br)

## 2026-11-28 — Cobertura do PT-BR reconferida

- Conferidos os 346 registros do inventário inicial contra o piloto. São 260 localizados e 86 preservados. Capturas confirmaram textos gráficos em inglês na abertura, no fim de partida, em fases e nos mapas. [Cobertura e pendências](docs/15-PT-BR.md#cobertura-consolidada-e-pendências)

## 2026-11-27 — Falas finais do Cranky em PT-BR

- Revisadas as 16 falas finais e ajustadas 15 redações. A revisão cobriu o fim da campanha principal, a variante de 101% e as falas de primeiro e segundo lugar de Red Team e Yellow Team. [Resultados](docs/30-DIALOGOS-CRANKY-PT-BR.md#falas-do-encerramento-em-contexto)

## 2026-11-27 — Reclamações do Cranky em PT-BR

- Revisadas as 37 reclamações e ajustadas 15 redações, incluindo as piadas sobre os tons de cinza, a dificuldade dos jogos antigos e a barba que acompanha a cadeira. [Resultados](docs/30-DIALOGOS-CRANKY-PT-BR.md#reclamações-em-contexto-na-cabana)

## 2026-11-27 — Despedidas do Cranky em PT-BR

- Revisados os 32 textos de despedida e ajustadas 11 redações. As 31 variantes da tabela normal apareceram na cabana. A saída automática e o atalho Start levaram de volta ao mapa. [Resultados](docs/30-DIALOGOS-CRANKY-PT-BR.md#despedidas-em-contexto-na-cabana)

## 2026-11-27 — Dicas gerais do Cranky em PT-BR

- Revisadas as 32 dicas gerais do catálogo e ajustadas dez redações. As 31 variantes da tabela normal foram conferidas na cabana, incluindo as instruções sobre corrida, superpulo, tonel de metal e pneus. [Resultados](docs/30-DIALOGOS-CRANKY-PT-BR.md#dicas-gerais-em-contexto-na-cabana)

## 2026-11-27 — Retornos à cabana do Cranky em PT-BR

- Revisadas as 11 falas de revisita e ajustadas cinco redações. A seleção normal, a passagem para as dicas e a volta ao mapa foram conferidas com os Kongs juntos e separados. [Resultados](docs/27-RETORNO-RAPIDO-CRANKY-PT-BR.md#revisão-em-contexto-no-retorno-à-cabana)

## 2026-11-27 — Saudações do Cranky Kong em contexto

- Ajustadas cinco saudações. Uma delas agora serve tanto a um Kong sozinho quanto à dupla. A revisão conferiu as 31 variantes selecionadas no jogo e a renderização dos 41 textos catalogados. [Resultados](docs/29-SAUDACOES-COMPLETAS-CRANKY-PT-BR.md#revisão-em-contexto-na-cabana)

## 2026-11-27 — Revisitas do Funky Kong em contexto

- Revisadas as nove falas de revisita e ajustadas quatro redações. O jogo selecionou as falas para a dupla, para Donkey sozinho e para Diddy sozinho. [Resultados](docs/28-FUNKY-FALAS-COMPLETAS.md#revisão-em-contexto-em-funkys-flights)

## 2026-11-27 — Destaque da seleção de jogadores em PT-BR

- O brilho voltou a acompanhar a opção ativa nos três modos. O teste também conferiu os três slots, o cancelamento da exclusão, a exclusão em uma cópia de QA e a entrada em Kongo Jungle nos três modos. [Validação dos menus](docs/16-PILOTO-PT-BR.md#revisão-da-seleção-de-jogo-e-de-jogadores)

## 2026-11-26 — Apresentação do elenco em PT-BR

- Traduzidos sete títulos e quatro falas do Cranky. Os 36 nomes conservaram a grafia, a ordem e a posição. O teste confirmou a passagem para os créditos, o retorno ao título e o mesmo save final. [Resultados](docs/15-PT-BR.md#apresentação-do-elenco-em-pt-br)

## 2026-11-26 — Créditos reais em PT-BR

- Traduzidos o cabeçalho e as funções dos 25 registros finais. A rolagem exibiu os acentos e preservou as atribuições originais. O ensaio confirmou o retorno ao título e o mesmo save final. [Resultados](docs/15-PT-BR.md#créditos-reais-em-pt-br)

## 2026-11-26 — Créditos do navio em PT-BR

- Os sete registros da sequência falsa foram localizados com a grafia de brincadeira e os nomes na coluna original. O teste confirmou a volta da luta, o retorno ao título e o mesmo save final. [Resultados](docs/15-PT-BR.md#créditos-do-navio-em-pt-br)

## 2026-11-26 — Título do menu da Candy em PT-BR

- O piloto exibe **SALVAR COM A CANDY** acima dos slots e mantém **Candy's Save Point** no mapa. A comparação visual, a gravação do save e a reabertura em um novo processo passaram. [Resultados da validação](docs/15-PT-BR.md#título-integrado-no-piloto)

## 2026-11-26 — Áudio em janela verificado em Reptile Rumble

- A base e o piloto PT-BR tiveram sinal nas 2.076 leituras da sessão do jogo. O usuário ouviu o teste sem cortes durante o movimento. Duas passagens pela transição repetiram as pausas esperadas. A interrupção antiga de 1,49 s segue em investigação. [Resultados e cobertura](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#áudio-em-janela-na-caverna)

## 2026-11-25 — Sala do TNT de Barrel Cannon Canyon validada

- A versão base e o piloto PT-BR repetiram os dois bônus da fase desde o menu. O disparo pelo centro da segunda sala rendeu dez bananas e uma vida extra, com retorno ao controle. Ensaios a partir do canhão confirmaram a ficha do Enguarde à esquerda e 20 bananas à direita. [Resultados e roteiros](docs/31-INICIO-CAMPANHA-PT-BR.md#segundo-bônus-de-barrel-cannon-canyon-v14)

## 2026-11-25 — Primeiro bônus de Barrel Cannon Canyon confirmado desde o menu na base

- O roteiro da versão base passa pelos três bônus de Reptile Rumble, conclui Coral Capers e confirma a parede quebrada, os seis canhões, a coleta de 14 bananas e uma vida e o retorno com controle à fase. [Resultados e roteiros](docs/31-INICIO-CAMPANHA-PT-BR.md#primeiro-bônus-de-barrel-cannon-canyon-v14)

## 2026-11-25 — Primeiro bônus de Barrel Cannon Canyon testado

- O roteiro confirma o disparo contra a parede, a travessia dos seis canhões, a coleta de 14 bananas e uma vida extra e o retorno jogável à fase. O piloto PT-BR passou desde o menu. As duas compilações de QA coincidiram em 11 capturas a partir do mesmo estado na fase. [Resultados e roteiro](docs/31-INICIO-CAMPANHA-PT-BR.md#primeiro-bônus-de-barrel-cannon-canyon-v14)

## 2026-11-25 — Roteiro do terceiro bônus de Reptile Rumble publicado

- O roteiro confirmou a parede aberta com um barril, a coleta das 35 bananas com o pneu móvel, a recuperação pelo pneu fixo e o retorno com controle na caverna. A versão base e o piloto PT-BR coincidiram nos cinco pontos comparados em execução sem janela. [Resultados e roteiro](docs/31-INICIO-CAMPANHA-PT-BR.md#terceiro-bônus-de-reptile-rumble-v14)

## 2026-11-23 — Sala dos canhões de Reptile Rumble validada

- O roteiro confirmou os nove canhões da sequência automática, a coleta de 38 bananas com uma vida extra e o retorno com controle na caverna. A versão base e o piloto PT-BR coincidiram nos quatro pontos comparados em execução sem janela. [Resultados e roteiro](docs/31-INICIO-CAMPANHA-PT-BR.md#sala-dos-canhões-de-reptile-rumble-v14)

## 2026-11-23 — Primeiro bônus de Reptile Rumble validado

- O roteiro confirmou a parede aberta com um barril, a coleta de dez bananas e uma vida e o retorno jogável à caverna. A versão base e o piloto PT-BR coincidiram nos quatro pontos comparados em execução sem janela. [Resultados e roteiro](docs/31-INICIO-CAMPANHA-PT-BR.md#primeiro-bônus-de-reptile-rumble-v14)

## 2026-11-23 — Bônus de Ropey Rampage validados

- Dois roteiros confirmaram a travessia das seis cordas, a coleta da letra N, a escolha do barril correto, a vida extra e a volta ao controle na fase. A versão base e o piloto PT-BR coincidiram em oito pontos, em execução sem janela. [Resultados e roteiros](docs/31-INICIO-CAMPANHA-PT-BR.md#salas-de-bônus-de-ropey-rampage-v14)

## 2026-11-23 — Segundo bônus de Jungle Hijinxs validado

- O roteiro parou os três barris no símbolo do Rambi, coletou a ficha e voltou à fase com controle. A versão base e o piloto PT-BR coincidiram em cinco pontos, em execução sem janela. [Resultados e roteiro](docs/31-INICIO-CAMPANHA-PT-BR.md#segunda-sala-de-bônus-de-jungle-hijinxs-v14)

## 2026-11-23 — Primeiro bônus de Jungle Hijinxs validado

- Rambi abriu a primeira sala de bônus. O roteiro reproduziu a coleta de 40 bananas, uma vida extra e o retorno com controle na fase. A versão base e o piloto PT-BR coincidiram em quatro pontos de verificação. [Resultados e roteiro](docs/31-INICIO-CAMPANHA-PT-BR.md#primeira-sala-de-bônus-de-jungle-hijinxs-v14)

## 2026-11-23 — Ações de Jungle Hijinxs validadas

- O roteiro V06 reproduziu o rolamento contra o Kritter, o arremesso do barril DK, o resgate e o salto de Diddy e as trocas de controle. A versão base e o piloto PT-BR coincidiram em cinco pontos de verificação. [Resultados e roteiro](docs/31-INICIO-CAMPANHA-PT-BR.md#rolamento-barril-dk-e-troca-de-personagem-v06)

## 2026-11-23 — Executáveis portáteis inspecionados

- Adicionado um verificador de SHA-256, arquitetura x64, subsistema gráfico e importações de DLLs. As cópias portáteis testadas coincidiram com os builds locais e apresentaram as mesmas dependências diretas. A execução em Windows sem ferramentas de desenvolvimento segue na V19. [Inspeção e roteiro](docs/05-VALIDACAO.md#inspeção-do-executável-portátil-v19)

## 2026-11-23 — Modo de imagem lembrado ao reabrir

- A versão base e o piloto PT-BR recuperam a última escolha do F6 após o encerramento normal. Os testes verificaram Preencher e 4:3 em perfis do projeto e portáteis, incluindo falha de gravação e preservação dos saves. [Validação V19](docs/05-VALIDACAO.md#preferência-de-imagem-no-windows-v19)

## 2026-11-23 — Abertura direta em pasta portátil

- O executável encontra a ROM local a partir de sua própria pasta. Na abertura portátil, o perfil fica em `data/` junto ao executável. Oito aberturas sem argumentos verificaram as duas versões, a estrutura de projeto e a portátil, com reabertura de save e backup. [Validação V18](docs/05-VALIDACAO.md#abertura-direta-no-windows-v18)

## 2026-11-23 — Áudio após salvar na Candy medido

- A comparação V17 localizou a primeira diferença digital nos quadros 4.832–4.835. Na volta ao mapa, as janelas medidas mostraram deslocamento de 0,62 a 1,25 ms. Os 65 testes Python passaram. [Medição quadro a quadro](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#diferença-digital-após-salvar-na-candy-v17)

## 2026-11-23 — Menu de salvamento da Candy revisado

- Adicionado um teste reproduzível da fala, do menu de slots e da volta ao mapa. A fala muda no piloto, o título do menu segue em inglês e as imagens do mapa e os saves coincidem. Duas rodadas repetiram uma diferença digital de áudio depois da confirmação do slot. A revisão do título segue em V16 e a diferença de áudio em V17. [Resultados](docs/15-PT-BR.md#título-do-menu-de-salvamento-da-candy-v16)

## 2026-11-23 — Cobertura do piloto PT-BR conferida

- A auditoria V15 confirmou que o manifesto do piloto cobre exatamente os 217 intervalos de diálogos do catálogo parcial. Os 50 nomes do mapa permanecem preservados. Créditos, elenco e telas restantes seguem em revisão. Os 62 testes Python passaram. [Resultados e comando](docs/15-PT-BR.md#auditoria-de-cobertura-do-piloto-v15)

## 2026-11-23 — Suporte a controle XInput no Windows

- A Rev 1 base e o piloto PT-BR passam a reconhecer controle XInput para o primeiro jogador, com detecção automática e reconexão. Os três alvos do CTest passaram nos dois builds. O ensaio com controle físico está pendente. [Controles e roteiro](docs/11-TESTE-INTERATIVO.md#controle-xinput)

## 2026-11-23 — Visitas em Monkey Mines verificadas

- Confirmadas as falas amostradas de Cranky, Funky e Candy em PT-BR, o voo de Funky até Kongo Jungle e a reabertura do save da Candy. O slot preservou o acesso à arena de Master Necky. [Roteiros e validação](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#visitas-de-serviço-em-monkey-mines)

## 2026-11-23 — Interrupção na caverna investigada

- Seis rodadas no executável do jogador tiveram sinal em todas as leituras. Duas novas passagens pelo roteiro da transição confirmaram as pausas do áudio do jogo. A interrupção longa permanece como ocorrência isolada em DKC-BUG-5. [Diagnóstico](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#repetição-no-piloto-e-diagnóstico-da-espera)

## 2026-11-22 — Áudio Win32 medido em movimento

- Seis ensaios em Jungle Hijinxs e da cabana do Cranky até Reptile Rumble confirmaram as cenas, os estados finais e as pausas do PCM gerado. Uma passagem pela caverna teve uma interrupção adicional de apresentação e áudio, registrada para investigação. [Medição](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#áudio-em-movimento-e-na-transição-para-a-caverna)

## 2026-11-22 — Rota principal repetida do início ao fim

- Os três replays de 254.444 quadros no piloto PT-BR tiveram as mesmas transições, imagem final, memória, áudio gerado e save. Os três perfis reabriram em Jungle Hijinxs com o mesmo save. [Validação V13](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#repetição-determinística-da-rota-principal)

## 2026-11-22 — Suíte pública do upstream repetida

- Adicionado o workflow do GitHub Actions para a revisão pública fixada. Ubuntu aprovou 307 casos e registrou cinco pulos. No Windows, seis casos antes pulados passaram com LLVM MinGW e os dois erros de ligação dos testes HD foram identificados. [Resultados e logs](docs/05-VALIDACAO.md#suíte-pública-do-upstream)

## 2026-11-22 — Testes do port integrados ao CTest

- O CTest passou a executar o teste nativo de apresentação e a suíte Python com o auxiliar de saves da configuração selecionada. Os dois alvos passaram na Rev 1 base e no piloto PT-BR, com 59 testes Python em cada configuração. [Validação](docs/05-VALIDACAO.md#ctest-no-windows)

## 2026-11-22 — Áudio medido no aplicativo Windows

- Medido o sinal da sessão de áudio do piloto PT-BR em duas rodadas por fase em Jungle Hijinxs e Reptile Rumble. Todas as 2.698 leituras analisadas tiveram sinal. A escuta em janela continua pendente. [Relatório](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#medição-da-sessão-de-áudio-no-win32)

## 2026-11-22 — Prévia de rolagem dos créditos em PT-BR

- Adicionado um gerador de prévia HTML para testar acentos, pausa, posição da rolagem e largura de linhas com um catálogo próprio.
- O ensaio no Edge passou em 390 e 1.100 pixels, com referências de 24 e 28 caracteres por linha. A conferência da fonte do jogo continua pendente. [Prévia da rolagem](docs/15-PT-BR.md#prévia-da-rolagem-com-texto-próprio).

## 2026-11-22 — Créditos revisados no piloto PT-BR

- A revisão das duas sequências confirmou sete registros no bloco falso e 25 no real no inventário da Rev 1. O trecho falso inclui a pergunta final antes da retomada da luta.
- As 58 capturas de QA confirmaram a rolagem e as transições. Os 59 testes Python passaram. A localização em jogo continua pendente. [Relatório](docs/15-PT-BR.md#revisão-em-jogo-dos-créditos).

## 2026-11-19 — Final da campanha validado

- King K. Rool caiu após dez golpes. O teste confirmou as investidas, as ondas de balas de canhão, a retomada após os créditos falsos e a vitória.
- O roteiro de 254.444 quadros chega às falas finais do Cranky, à apresentação do elenco, aos créditos reais e à tela de título. Ao reabrir o jogo, o slot 1 mostrou 00:54 e 34% e carregou em *Jungle Hijinxs*.
- Os 59 testes Python passaram. A escuta em janela e a localização dos créditos continuam pendentes. [Relatório e roteiro](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#gang-plank-galleon-e-final-da-campanha).

## 2026-11-19 — Necky's Revenge concluído

- A luta confirmou cinco golpes após sequências de uma a cinco nozes. A banana gigante apareceu, e o mapa geral selecionou *Gang-Plank Galleon* automaticamente, com 13 vidas e 24 bananas.
- Dois perfis de QA reproduziram os 2.315 quadros novos a partir dos estados salvos do mapa. As 24 capturas e a WRAM final coincidiram, os 2.048 bytes da SRAM da Candy foram preservados e os 59 testes Python passaram. [Relatório e roteiro](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-neckys-revenge).

## 2026-11-19 — Platform Perils concluída

- A rota principal passou pelas plataformas móveis, pelos pneus suspensos e pelos Krushas. O roteiro de 220.624 quadros termina com *Necky's Revenge* selecionado, 13 vidas e 24 bananas.
- O teste em perfil separado confirmou a perda de uma vida numa queda e a reentrada pelo checkpoint.
- As 80 capturas e a WRAM final coincidiram entre os replays iniciados no menu e no mapa. Os 59 testes Python passaram. [Relatório e roteiro](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-platform-perils).

## 2026-11-19 — Loopy Lights concluída

- A rota principal atravessou os fossos, as plataformas móveis, os pneus, os Zingers e a subida com barris rolantes. O roteiro de 212.344 quadros termina em *Platform Perils*, com 12 vidas e 82 bananas.
- Em perfil de QA separado, o toque no barril alternou a iluminação de OFF para ON, e a espera confirmou o retorno a OFF. O teste de queda confirmou a perda de uma vida e a reentrada pelo checkpoint.
- As 61 capturas e a WRAM final coincidiram entre os replays iniciados no menu e no mapa. Os 59 testes Python passaram. [Relatório e roteiro](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-loopy-lights).

## 2026-11-19 — Misty Mine concluída

- A rota principal atravessou as cordas, os fossos e os barris que geram inimigos. O roteiro de 206.398 quadros termina com *Loopy Lights* selecionada, 12 vidas e 50 bananas.
- Em perfis separados, foram confirmadas a reentrada pelo checkpoint e a coleta das quatro letras KONG no bônus da corda longa, com uma vida extra e retorno à fase.
- As 55 capturas e a WRAM final coincidiram entre as reproduções iniciadas no menu e no mapa. Os 59 testes Python passaram. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-misty-mine).

## 2026-11-19 — Manic Mincers concluída

- A rota principal passou pelos Mincers, cruzou quatro fossos com plataformas e usou o pneu para saltar acima do par final. A coleta de bananas rendeu uma vida extra e o roteiro terminou em Misty Mine com 12 vidas e 16 bananas.
- A morte e a reentrada pelo checkpoint foram confirmadas em um perfil de QA separado. As 55 capturas e a WRAM final coincidiram entre as reproduções iniciadas no menu e no mapa. Os 59 testes Python passaram. [Roteiro de 200.157 quadros e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-manic-mincers).

## 2026-11-18 — Tanked Up Trouble concluída

- O roteiro registra 23 abastecimentos da plataforma, a travessia até a saída e o retorno ao mapa com *Manic Mincers* selecionada, 11 vidas e 93 bananas.
- Em um perfil de QA separado, a morte consumiu uma vida e a fase reabriu pelo checkpoint. [Roteiro de 194.983 quadros e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-tanked-up-trouble).
- As 81 capturas e a WRAM final coincidiram entre a reprodução iniciada no menu e a iniciada no estado salvo de QA. A SRAM do slot 1 preservou o registro validado na Candy. Os 59 testes Python passaram.

## 2026-11-18 — Boss Dumb Drum derrotado e Chimp Caverns liberado

- Donkey venceu os cinco pares da arena, e a animação de vitória mostrou a banana gigante. A seleção de Chimp Caverns foi confirmada no mapa geral.
- O roteiro de 185.077 quadros termina com Tanked Up Trouble selecionada no mapa de Chimp Caverns, 11 vidas e 72 bananas. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#boss-dumb-drum-e-chegada-a-chimp-caverns).
- O replay desde o menu confirmou o estado inicial da luta. As duas reproduções a partir desse mapa coincidiram nas 33 capturas e na WRAM final. A SRAM da Candy preservou os mesmos 2.048 bytes. Os 59 testes Python passaram.
- Corrigidos no relatório de Blackout Basement os nomes dos Klumps e Klaptraps observados nas capturas.

## 2026-11-18 — Blackout Basement concluída

- As capturas mostraram o cenário escurecer e voltar a acender enquanto Diddy avançava. A rota principal passou pelas cordas, pelos elevadores e pelas plataformas que afundam. Um teste separado confirmou a reentrada pelo checkpoint após perder uma vida.
- O roteiro de 181.287 quadros termina com Boss Dumb Drum selecionado, 11 vidas e 72 bananas. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-blackout-basement).
- As 57 capturas e a WRAM final coincidiram entre os replays iniciados no menu e no mapa de Blackout Basement. A SRAM do slot 1 preservou o registro validado na Candy. Os 59 testes Python passaram.

## 2026-11-18 — Mine Cart Madness concluída

- A rota principal passou pelas trocas de carrinho, pelos pneus e pelos Zingers com 11 vidas. Um teste isolado confirmou que Diddy volta ao carrinho do checkpoint após perder uma vida.
- O roteiro de 176.304 quadros termina no mapa com Blackout Basement selecionada, 11 vidas e 60 bananas. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-mine-cart-madness).
- As 57 capturas e a WRAM final coincidiram entre o replay desde o menu e o replay iniciado no mapa de Mine Cart Madness. A SRAM do slot 1 preservou o registro validado na Candy. Os 59 testes Python passaram.

## 2026-11-18 — Poison Pond concluída

- A rota principal atravessou os corredores subaquáticos e as serras com 11 vidas. Um teste isolado confirmou a reentrada pelo checkpoint depois da perda de uma vida.
- O roteiro de 169.930 quadros termina com Mine Cart Madness selecionada e 24 bananas. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-poison-pond).
- As 42 capturas e a WRAM final coincidiram entre o replay desde o menu e o replay iniciado no mapa de Poison Pond. A SRAM do slot 1 manteve o estado validado na Candy. Os 59 testes Python passaram.

## 2026-11-18 — Elevator Antics concluída

- A rota passou pelas cordas, pelo ninho de Zingers e pelos elevadores. Um teste separado confirmou a reentrada pelo checkpoint após perder uma vida.
- O roteiro de 160.795 quadros termina no mapa de Kremkroc Industries Inc. com Poison Pond selecionada e 11 vidas, incluindo uma vida extra pelas bananas. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-elevator-antics).
- As 60 capturas de controle coincidiram entre as execuções de QA. A reprodução do menu ao mapa no piloto headless confirmou a imagem final, a WRAM e o salvamento. Passaram os 59 testes Python.

## 2026-11-17 — Trick Track Trek concluída

- A rota atravessou as duas plataformas sobre trilhos, ativou o checkpoint e passou pelos inimigos e pelos barris da passarela final. Um teste separado confirmou a reentrada pelo checkpoint após uma queda.
- O roteiro de 153.169 quadros termina no mapa de Kremkroc Industries Inc. com Elevator Antics selecionada, dez vidas e 79 bananas. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-trick-track-trek).
- A execução desde o menu e a repetição iniciada no mapa de Trick Track Trek geraram 42 capturas idênticas. O piloto headless confirmou a imagem final, a WRAM e o salvamento. Passaram os 59 testes Python.

## 2026-11-17 — Apresentação e fluxo de trabalho do projeto

- O README mostra a capa seguida do GIF **Tradução PT-BR em andamento**, antes do título. A animação representa o estado do piloto enquanto a revisão em jogo segue aberta.
- As instruções do repositório reúnem os pontos de consulta para retomar a campanha, registrar evidências e publicar alterações.

## 2026-11-17 — Oil Drum Alley concluída

- A rota passou pelo canhão oculto, pelos tambores em chamas e pelos pneus suspensos. Um teste separado confirmou a reentrada pelo checkpoint após uma queda.
- O roteiro de 142.970 quadros termina no mapa de Kremkroc Industries Inc. com Trick Track Trek selecionada, dez vidas e 64 bananas. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-oil-drum-alley).
- A reprodução desde o menu e a repetição iniciada no mapa de Oil Drum Alley geraram 49 capturas idênticas. Passaram os 59 testes Python.

## 2026-11-16 — Really Gnawty derrotado

- O teste confirmou os cinco golpes, a animação de vitória e a liberação de Kremkroc Industries Inc. As dez vidas e 53 bananas foram preservadas.
- O roteiro de 137.350 quadros termina no mapa industrial, com Oil Drum Alley selecionada. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#really-gnawty-e-chegada-a-kremkroc-industries-inc).
- A reprodução desde o menu e a repetição iniciada no mapa de Really Gnawty Rampage geraram 13 capturas idênticas. Passaram os 59 testes Python.

## 2026-11-16 — Rope Bridge Rumble concluída

- A rota atravessou os pneus suspensos e as plataformas móveis. Um teste separado confirmou a reentrada pelo checkpoint após uma morte.
- O mapa selecionou Really Gnawty Rampage automaticamente no fim do roteiro de 134.644 quadros, com dez vidas e 53 bananas. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-rope-bridge-rumble).
- A reprodução desde o menu e a repetição a partir da Candy geraram 45 capturas idênticas. Passaram os 59 testes Python.

## 2026-11-16 — Salvamento validado em Gorilla Glacier

- O roteiro saiu do mapa, entrou em Candy's Save Point e gravou o slot 1 com 00:28 e 21%.
- O menu mostrou os mesmos dados após a reabertura. O jogo voltou ao ponto da Candy em Gorilla Glacier. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#salvamento-da-candy-em-gorilla-glacier).
- O arquivo de 2.048 bytes e o backup coincidiram após a reabertura em Win32 e headless. Os 59 testes Python passaram.

## 2026-11-16 — Torchlight Trouble concluída

- A rota abriu a caixa de Squawks, atravessou as plataformas móveis e ativou o checkpoint. Um teste separado confirmou a reentrada pelo checkpoint com a lanterna acesa.
- Depois da saída, um toque para a direita selecionou Candy's Save Point. O roteiro termina no quadro 129.094, com dez vidas e 34 bananas. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-torchlight-trouble).
- As duas execuções desde o menu em perfis novos geraram a mesma imagem final e o mesmo arquivo de salvamento. Passaram os 59 testes Python.

## 2026-11-16 — Croctopus Chase concluída

- A rota recuperou Donkey no barril DK, ativou o checkpoint e ganhou uma vida extra nos túneis. Um teste separado confirmou a reentrada pelo checkpoint após uma morte.
- O retorno ao mapa selecionou Cranky's Cabin. Um toque para cima selecionou Torchlight Trouble no quadro 125.724, com dez vidas e 11 bananas.
- Corrigida a validação de `FRAMES` no headless para reproduzir roteiros acima de 120 mil quadros. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-croctopus-chase).
- As duas execuções desde o menu em perfis novos geraram a mesma captura final e o mesmo arquivo de salvamento. Passaram os 59 testes Python.

## 2026-11-16 — Ice Age Alley concluída

- O percurso usou Expresso no primeiro vão, ativou o checkpoint e atravessou as cordas, incluindo o salto do pneu.
- O mapa selecionou Croctopus Chase automaticamente. O roteiro termina no quadro 114.560, com nove vidas e 80 bananas.
- As duas execuções desde o menu em perfis novos geraram capturas finais idênticas. Passaram os 59 testes Python. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-ice-age-alley).

## 2026-11-16 — Slipslide Ride concluída

- A rota usou cordas azuis e roxas, ativou o checkpoint e subiu o último trecho com 16 saltos alternados entre duas cordas.
- O mapa selecionou Ice Age Alley automaticamente. O roteiro termina no quadro 109.605, com nove vidas e 57 bananas.
- As duas execuções desde o menu em perfis novos geraram capturas finais idênticas. Passaram os 59 testes Python. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-slipslide-ride).

## 2026-11-15 — Snow Barrel Blast concluída

- A rota atravessou a nevasca, ativou o barril de checkpoint e passou pelo atalho de canhões, onde rendeu uma vida extra.
- O mapa liberou Slipslide Ride. O roteiro termina no quadro 103.582, com oito vidas e 89 bananas.
- As duas execuções desde o menu em perfis novos geraram capturas finais idênticas. Passaram os 59 testes Python. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-snow-barrel-blast).

## 2026-11-15 — Queen B. derrotada e Gorilla Glacier aberto

- Confirmados os cinco golpes em Bumble B Rumble e a animação da banana gigante, com sete vidas preservadas.
- Gorilla Glacier abriu com Snow Barrel Blast selecionada no quadro 98.224, com sete vidas e 59 bananas.
- As duas execuções desde o menu em perfis novos geraram capturas finais idênticas. Passaram os 59 testes Python. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#queen-b-e-chegada-a-gorilla-glacier).

## 2026-11-15 — Clam City concluída

- A rota desviou dos cardumes e das pérolas, ativou o checkpoint e ajustou a profundidade para passar pelos Croctopus.
- O mapa selecionou Bumble B Rumble no quadro 94.899, com sete vidas e 59 bananas.
- As duas execuções desde o menu em perfis novos geraram capturas finais idênticas. Passaram os 59 testes Python. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-clam-city).

## 2026-11-14 — Orang-utan Gang concluída

- A rota ativou o checkpoint, passou pelos barris dos Manky Kongs e preservou as sete vidas.
- O mapa voltou em Cranky’s Cabin. Um toque à esquerda selecionou Clam City no quadro 88.509, com sete vidas e 37 bananas.
- As duas execuções desde o menu em perfis novos geraram capturas finais idênticas. Passaram os 59 testes Python. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-orang-utan-gang).

## 2026-11-14 — Temple Tempest concluída

- A rota passou pelas rodas dos Gnawtys, pelas cordas e pelos pneus, ativou o checkpoint e ganhou uma vida ao completar 100 bananas.
- O mapa voltou em Candy’s Save Point. Um toque à direita selecionou Orang-utan Gang no quadro 84.234, com sete vidas e 13 bananas.
- As duas execuções desde o menu em perfis novos geraram capturas finais idênticas. Passaram os 59 testes Python. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-temple-tempest).

## 2026-11-14 — Forest Frenzy concluída

- Ajustada a altura nas cordas móveis para passar pelos Zingers e pelos abutres. A rota ativou o checkpoint e preservou as seis vidas.
- Temple Tempest ficou selecionada no mapa de Vine Valley no quadro 78.949, com 82 bananas. As duas execuções desde o menu em perfis novos geraram capturas finais idênticas. Passaram os 59 testes Python. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-forest-frenzy).

## 2026-11-13 — Tree Top Town concluída

- Sincronizados os disparos dos barris móveis. A rota ativou o checkpoint, usou o pneu para chegar à saída e preservou as seis vidas.
- Confirmados o retorno ao mapa de Vine Valley no quadro 72.395 e a seleção de Forest Frenzy no quadro 72.546, com 52 bananas. As duas execuções desde o menu em perfis novos geraram capturas finais idênticas. Passaram os 59 testes Python. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-tree-top-town).

## 2026-11-13 — Vulture Culture concluída

- Ajustados os disparos dos barris para atravessar os vãos entre abutres e Zingers. As seis vidas foram preservadas durante toda a fase.
- Confirmada a saída para o mapa de Vine Valley com Tree Top Town selecionada no quadro 68.009 e 38 bananas. As duas execuções desde o menu em perfis novos geraram capturas finais idênticas. Passaram os 59 testes Python. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-vulture-culture).

## 2026-11-13 — Master Necky derrotado e Vine Valley aberto

- Validada a luta de Necky's Nuts com cinco golpes e seis vidas preservadas. Após a animação da banana gigante, o mapa geral selecionou Vine Valley.
- Confirmada a seleção de Vulture Culture no quadro 62.704. As duas repetições desde o menu em perfis novos geraram a mesma captura final. Passaram os 59 testes Python. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#master-necky-e-chegada-a-vine-valley).

## 2026-11-13 — Millstone Mayhem concluída

- Validada a travessia das mós e dos vãos com checkpoint ativado e uma vida extra obtida ao completar 100 bananas. Nenhuma vida foi perdida na fase.
- Confirmados o retorno a Monkey Mines no quadro 60.258 e a seleção de Necky's Nuts no quadro 60.409, com seis vidas. As duas repetições desde o menu geraram a mesma captura final. Passaram os 59 testes Python. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-millstone-mayhem).

## 2026-11-13 — Stop & Go Station concluída

- Ajustada a sequência de comandos para atravessar os três apoios com Rockkrocs e as plataformas móveis com cinco vidas preservadas.
- Confirmados o retorno a Monkey Mines no quadro 55.149 e a seleção de Millstone Mayhem no quadro 55.451. O piloto headless e o coletor de QA geraram a mesma captura final desde o menu. Passaram os 59 testes Python. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-stop--go-station).

## 2026-11-13 — Bouncy Bonanza concluída

- Validada a travessia desde o menu, com cinco vidas preservadas em Bouncy Bonanza. O roteiro passa pelo túnel inferior, pelos Zingers e pela plataforma móvel final.
- Confirmado o retorno a Monkey Mines com Stop & Go Station selecionada no quadro 50.529. Passaram os 59 testes Python. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#saída-de-bouncy-bonanza).

## 2026-11-13 — Rota contínua até Bouncy Bonanza

- Ajustados os comandos de salto em Mine Cart Carnage. A repetição desde o menu em perfil novo, sem snapshots, confirmou o mapa de Monkey Mines no quadro 45.981 e a abertura de Bouncy Bonanza no quadro 46.272, com cinco vidas e 40 bananas.
- O piloto headless reproduziu a mesma imagem final do coletor de QA. Passaram os 59 testes Python. [Roteiro e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#roteiro-contínuo-até-bouncy-bonanza).

## 2026-11-12 — Revisão do roteiro de Monkey Mines

- Publicada a sequência de 40.473 quadros desde o menu até Mine Cart Carnage. Repetidos o salvamento com progresso real na Candy e a recuperação da mesma SRAM em processos novos headless e Win32, com backup idêntico. Passaram 59 testes Python.
- O roteiro local de 45.948 quadros repete os hashes anteriores, mas termina na área inicial de Mine Cart Carnage. A chegada a Bouncy Bonanza foi confirmada em execução separada a partir de snapshot. A rota contínua pelo carrinho precisa ser consolidada. [Relatório e reprodução](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md).

## 2026-11-12 — Mine Cart Carnage concluída e chegada em Bouncy Bonanza

- Exploração de **Mine Cart Carnage** com pontos de restauração. A rota de QA chegou à saída com 6 vidas e 37 bananas.
- Sequência complexa de trilhos superada: transferência dos saltos 41 e 42 calculada para aterrissar do trilho superior quebrado diretamente no carrinho que corre pelo trilho inferior (câmera ~17.000).
- Salto final 45 (espera de 138 quadros, pulo de 35 quadros) executado no quadro 45.428, ejetando o Kong do carrinho diretamente para a área de saída sem colisão com o batente do trilho.
- A partir do snapshot do salto 44, retorno ao mapa de **Monkey Mines** e chegada diante de **Bouncy Bonanza** no quadro 45.948.
- A sequência local `campaign-to-bouncy-bonanza.inputs` foi arquivada como tentativa. A revisão acima registra a divergência observada ao reproduzir desde o menu.
- Documentação sincronizada em `Etapas e pendências`, `Repasse para o Gemini` (Notion) e arquivos locais do projeto.

## 2026-11-12 — Winky's Walkway concluída e entrada em Mine Cart Carnage

- **Winky's Walkway** (Mundo 2, Fase 1) 100% concluída de forma totalmente determinística. 15 obstáculos superados sem sofrer qualquer dano: saltos precisos sobre abismos, plataformas suspensas, sequências de Neckys e rolamentos contra Kritters.
- Salto final executado a partir da plataforma superior (quadro 39.558) para a rampa final de madeira (quadro 39.607). Coleta de bananas na subida e ativação do barril de saída no quadro 39.757 com 4 vidas intactas e 72 bananas.
- Dança da vitória do Diddy com rádio boombox e fanfarra de encerramento da fase. Fade-out e retorno ao mapa de **Monkey Mines** (`entrance=002e`, `scene=0006`) no quadro 39.997.
- Caminhada automática dos Kongs pela trilha do mapa concluída com parada no ponto de **Mine Cart Carnage** no quadro 40.092.
- Acionamento da entrada com botão B no quadro 40.093. Carregamento completo do estágio (`scene=0005`, `camera=17`) verificado no quadro 40.178 / 40.473.
- Roteiro determinístico consolidado e verificado com sucesso desde o cold boot (quadro 0 a 40.473) no arquivo `evidence/2026-11-10/pt-BR/campaign-start/campaign-to-mine-cart-carnage.inputs` (40.473 quadros).
- Documentação sincronizada em `Etapas e pendências`, `Repasse para o Gemini` e arquivos locais do projeto.

## 2026-11-12 — Derrota de Very Gnawty e entrada em Monkey Mines

- Chefe Very Gnawty (Mundo 1) derrotado na arena com Donkey Kong: 5 acertos consecutivos sem sofrer dano (quadro 36.510). Evasão da investida mortal do chefe executada com salto no quadro 36.570, preservando todas as 4 vidas de Donkey Kong.
- Queda e coleta da banana gigante no quadro 36.870, fanfarra de vitória de fim de mundo e fade-out no quadro 37.136. Transição pelo mapa geral da ilha (`entrance=00ec`) até o mapa de Monkey Mines (`entrance=00ed`) no quadro 37.241.
- Posição estabilizada no mapa de Monkey Mines no quadro 37.620 com 4 vidas intactas e 55 bananas.
- Entrada na primeira fase de Monkey Mines (**Winky's Walkway**, `entrance=00d9`) executada com botão B.
- Roteiro integral determinístico desde o boot frio consolidado em `evidence/2026-11-10/pt-BR/campaign-start/campaign-to-monkey-mines.inputs` (37.620 quadros).
- Documentação sincronizada em `docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md`, `docs/06-ETAPAS-E-PENDENCIAS.md`, `.project-local.md` e páginas do Notion.

## 2026-11-11 — Barrel Cannon Canyon, Candy e Persistência a Frio

- **Barrel Cannon Canyon:** Sequência de canhões móveis e obstáculos de chão superados até a caverna de saída. Fase concluída no quadro 34.466 com 4 vidas preservadas.
- **Candy's Save Point:** Visita via navegação no mapa de Kongo Jungle no quadro 34.818. Diálogo da Candy em PT-BR conferido e salvamento efetuado no quadro 35.218.
- **Persistência a Frio (Cold Save):** Validação executada via `audio-driver/cold_save.py` no perfil `gemini-clean-cold-report`. SRAM gravada em `saves/save.srm` com exatamente 2.048 bytes e SHA-256 `72d519d25cce21886142567427185942b8f2480ee9c7f0a7d912730830ea3207`. Backup automático `save.srm.bak` idêntico gerado na abertura. Hashes de framebuffer, WRAM e SRAM rigorosamente idênticos entre o runner headless e o aplicativo desktop Win32 (`DKC-Rev1-PTBR-Piloto.exe`).
- Roteiro consolidado em `evidence/2026-11-10/pt-BR/campaign-start/campaign-to-candy.inputs` (35.218 quadros desde o boot limpo).

## 2026-11-10 — Início da campanha PT-BR

- Repetida a rota desde um perfil vazio, com morte, retorno ao mapa, nova entrada e conclusão de Jungle Hijinxs e Ropey Rampage.
- Visitada a cabana do Cranky pelo mapa. Conferidas a saudação, a dica de Coral Capers, a dica do superpulo e a despedida em PT-BR. O roteiro termina na entrada de Reptile Rumble.
- No retorno ao mapa de Jungle Hijinxs, as versões inglesa e PT-BR apresentaram o mesmo framebuffer, WRAM, SRAM e hash acumulado de áudio. [Relatório 31](docs/31-INICIO-CAMPANHA-PT-BR.md).
- Na entrada da caverna, as imagens e os estados de memória coincidiram. A diferença no áudio acumulado do percurso até esse ponto ficou registrada para investigação. Passaram 59 testes Python.

## 2026-11-10 — Inventário inglês de diálogos integrado ao piloto

- Integradas 117 falas do Cranky entre finais, dicas gerais, despedidas e reclamações. O piloto reúne 217 diálogos para USA Rev 1.
- Restaurada a referência a rinocerontes na saudação 0x3C0C2C. A dica de corrida 0x3C1796 indica X, conforme o teclado padrão do port.
- Atualizados o README, as etapas, o catálogo privado e o verificador de diálogos. O relatório 30 reúne as galerias e as verificações do lote.
- Passaram 52 testes Python e as 118 comparações de diálogos. Áudio e memória coincidiram com o original, com diferenças de imagem restritas à faixa do texto. Menus, entrada da fase e o ciclo Candy/reinício passaram na regressão.

## 2026-11-07 — Quarenta e uma saudações do Cranky

- Integradas 35 saudações adicionais, somando 41 saudações e 100 diálogos no piloto. A comparação individual das 41 saudações e o ciclo de salvar e reabrir passaram. [Relatório 29](docs/29-SAUDACOES-COMPLETAS-CRANKY-PT-BR.md).

## 2026-11-07 — Treze falas completas do Funky Kong em PT-BR

- Integradas as nove mensagens inglesas de revisita do Funky Kong (`0x3C0374–0x3C038C`, de `0x3C3334` a `0x3C3575`), concluindo todas as treze falas identificadas do personagem com preservação de Kongs, Jungle Hijinxs, Cranky, Candy, DK, Donkey e Diddy.
- Acrescentadas nove regiões de dados; as 65 regiões anteriores e a fonte compartilhada mantêm os mesmos bytes (`b8d02225…`). O piloto passa a aplicar 74 regiões em memória (65 diálogos no total).
- Cinquenta e dois testes passaram. As nove falas mantiveram áudio e WRAM inteira iguais ao original, com mudanças visuais só na faixa do diálogo e capturas legíveis, sem cortes. Regressão das falas de abertura do Funky, menus/entrada da fase e ciclo Candy/reinício aprovados em QA isolado.
- Criados galeria privada, catálogo `draft-13` (65 rascunhos) e relatório 28. Revisão humana e campanha continuam pendentes.
- ROM, executável habitual e saves pessoais preservados; nenhuma nova instalação.

## 2026-11-07 — Onze falas de retorno rápido do Cranky em PT-BR

- Integradas as onze mensagens únicas da tabela inglesa de retorno rápido do Cranky (`0x3C0144–0x3C0164`, de `0x3C2E3B` a `0x3C301E`), mantendo ponteiros, comprimentos exatos em bytes, números de linhas, terminadores, paridades e o tom sarcástico original.
- Acrescentadas onze regiões de dados; as 54 regiões anteriores e a fonte compartilhada mantêm os mesmos bytes (`f0a3f4f7…`). O piloto passa a aplicar 65 regiões em memória (56 diálogos no total).
- Cinquenta e um testes passaram. As onze falas mantiveram áudio e WRAM inteira iguais ao original, com mudanças visuais só na faixa do diálogo e capturas legíveis, sem cortes. Regressão das saudações anteriores do Cranky, menus/entrada da fase e ciclo Candy/reinício aprovados em QA isolado.
- Criados galeria privada, catálogo `draft-12` (56 rascunhos) e relatório 27. Revisão humana e campanha continuam pendentes.
- ROM, executável habitual e saves pessoais preservados; nenhuma nova instalação.

## 2026-11-07 — Cinco dicas de Chimp Caverns em PT-BR

- Integradas as cinco dicas do grupo de Chimp Caverns na tabela inglesa da Rev 1 (`0x3C01C4–0x3C01D4`): Manic Mincers, Misty Mine, Loopy Lights, Platform Perils e Tanked Up Trouble, concluindo todas as 27 dicas de fases dos seis mundos com nomes completos, Diddy, TNT e pistas preservados.
- Acrescentadas cinco regiões de dados; as 49 regiões anteriores e a fonte compartilhada mantêm os mesmos bytes (`53285419…`). O piloto passa a aplicar 54 regiões em memória.
- Quarenta e nove testes passaram. As cinco dicas mantiveram áudio e WRAM inteira iguais ao original, com mudanças visuais só na faixa do diálogo e capturas legíveis, sem cortes. Regressão das dicas anteriores de Kongo Jungle, Monkey Mines, Vine Valley, Gorilla Glacier e Kremkroc Industries Inc., menus/entrada da fase e ciclo Candy/reinício aprovados em QA isolado.
- Criados galeria privada, catálogo `draft-11` (45 rascunhos) e relatório 26. Revisão humana e coleta dos segredos continuam pendentes.
- ROM, executável habitual e saves pessoais preservados; nenhuma nova instalação.

## 2026-11-07 — Cinco dicas de Kremkroc Industries Inc. em PT-BR

- Integradas as cinco dicas do grupo de Kremkroc Industries Inc. na tabela inglesa da Rev 1 (`0x3C01B4–0x3C01C4`): Elevator Antics, Trick Track Trek, Mine Cart Madness, Poison Pond e Blackout Basement, com nomes completos, Gnawty e pistas preservados.
- Acrescentadas cinco regiões de dados; as 44 regiões anteriores e a fonte compartilhada mantêm os mesmos bytes (`7db42041…`). O piloto passa a aplicar 49 regiões em memória.
- Quarenta e oito testes passaram. As cinco dicas mantiveram áudio e WRAM inteira iguais ao original, com mudanças visuais só na faixa do diálogo e capturas legíveis, sem cortes. Regressão das dicas anteriores de Kongo Jungle, Monkey Mines, Vine Valley e Gorilla Glacier, menus/entrada da fase e ciclo Candy/reinício aprovados em QA isolado.
- Criados galeria privada, catálogo `draft-10` (40 rascunhos) e relatório 25. Revisão humana e coleta dos segredos continuam pendentes.
- ROM, executável habitual e saves pessoais preservados; nenhuma nova instalação.

## 2026-11-07 — Cinco dicas de Gorilla Glacier em PT-BR

- Integradas as cinco dicas do grupo de Gorilla Glacier na tabela inglesa da Rev 1 (`0x3C01A4–0x3C01B4`): Snow Barrel Blast, Croctopus Chase, Ice Age Alley, Slipslide Ride e Torchlight Trouble, com nomes completos, Croctopus, TNT e pistas preservados.
- Acrescentadas cinco regiões de dados; as 39 regiões anteriores e a fonte compartilhada mantêm os mesmos bytes (`e80b1b28…`). O piloto passa a aplicar 44 regiões em memória.
- Quarenta e sete testes passaram. As cinco dicas mantiveram áudio e WRAM inteira iguais ao original, com mudanças visuais só na faixa do diálogo e capturas legíveis, sem cortes. Regressão das dicas anteriores de Kongo Jungle, Monkey Mines e Vine Valley, menus/entrada da fase e ciclo Candy/reinício aprovados em QA isolado.
- Criados galeria privada, catálogo `draft-09` (35 rascunhos) e relatório 24. Revisão humana e coleta dos segredos continuam pendentes.
- ROM, executável habitual e saves pessoais preservados; nenhuma nova instalação.

## 2026-11-07 — Três dicas de Vine Valley em PT-BR

- Identificado o grupo de Vine Valley na tabela inglesa da Rev 1 em `0x3C01D4–0x3C01E4` (sexto grupo de ponteiros, separado de Gorilla Glacier, Kremkroc Industries Inc. e Chimp Caverns). Integradas as três dicas de Orang-utan Gang, Tree Top Town e Temple Tempest com nomes completos e pistas preservados.
- Acrescentadas três regiões de dados; as 36 regiões anteriores e a fonte compartilhada mantêm os mesmos bytes (`a230a43e…`). O piloto passa a aplicar 39 regiões em memória.
- Quarenta e seis testes passaram. As três dicas mantiveram áudio e WRAM inteira iguais ao original (delta de passos interpretados zero em todas), com mudanças visuais só na faixa do diálogo e capturas legíveis, sem cortes. Regressão das dicas anteriores de Kongo Jungle e Monkey Mines, menus/entrada da fase e ciclo Candy/reinício aprovados em QA isolado.
- Criados galeria privada, catálogo `draft-08` (30 rascunhos) e relatório 23. Revisão humana e coleta dos segredos continuam pendentes.
- ROM, executável habitual e saves pessoais preservados; nenhuma nova instalação.

## 2026-11-06 — Quatro dicas de Monkey Mines em PT-BR

- Integradas dicas de Bouncy Bonanza, Stop & Go Station, Mine Cart Carnage e Millstone Mayhem. Nomes completos preservados; pneus, rinoceronte dourado, bananas e salto antecipado mantidos nas pistas.
- Acrescentadas quatro regiões de dados; as 32 anteriores e a fonte mantêm os mesmos bytes. Novos metadados e filtro de mundo separam as galerias de Kongo Jungle e Monkey Mines, sem alterar a seleção no aplicativo.
- Quarenta e cinco testes passaram. Quatro dicas com áudio e WRAM inteira iguais ao original, mudanças visuais só no texto e capturas legíveis, sem cortes. Regressão de Kongo Jungle, menus/entrada da fase e um ciclo Candy/reinício passou em QA isolado.
- Criados galeria privada, catálogo draft-07 e relatório 22, com registro das escolhas de contexto e dos limites de cobertura. Revisão humana e coleta dos segredos continuam pendentes.
- ROM, executável habitual e saves pessoais preservados; nenhuma nova instalação.

## 2026-11-06 — Cinco dicas de Kongo Jungle em PT-BR

- Integradas cinco dicas do Cranky para Jungle Hijinxs, Ropey Rampage, Barrel Cannon Canyon, Reptile Rumble e Coral Capers. Preservados Winky, Croctopus e as pistas físicas de cada texto.
- Conferidos os ponteiros Rev 1, tamanhos, linhas, paridades e associação de cada registro à fase. Acrescentadas cinco regiões; as 27 anteriores e a fonte permanecem byte a byte iguais.
- Quarenta e três testes passaram. Cinco dicas com áudio e WRAM inteira iguais ao original, diferenças visuais apenas no diálogo e capturas legíveis, sem cortes. Regressão de menus/entrada da fase e de duas saudações anteriores aprovada; um ciclo Candy/reinício coincidiu entre aplicativo, runner e disco com saves de QA isolados.
- Criados galeria privada, catálogo draft-06 e relatório 21. Registrado o aceite em relato da entrega anterior; as novas dicas aguardam revisão e coleta dos segredos em gameplay.
- ROM, executável habitual e saves pessoais preservados. Nenhuma nova instalação.

## 2026-11-06 — Correção do ê e primeiro lote do Cranky

- Corrigido o ê menor relatado pelo usuário na segunda fala do Funky. Preservadas todas as seis linhas do corpo original do e; acento colocado nas margens superiores, sem mudar o tamanho da célula.
- Integradas seis saudações do Cranky ao piloto, mantendo Donkey, Diddy, Donks e Funky Kong, tamanhos, linhas, terminadores, paridades e seleção original no aplicativo.
- Trinta e oito testes passaram. As seis saudações do Cranky mantiveram áudio e WRAM inteira iguais ao original, com diferenças visuais somente no diálogo. Funky/Candy, menus e entrada da fase passaram na regressão; um ciclo Candy/reinício coincidiu entre aplicativo, runner e disco em perfis de QA.
- Criadas prévias atualizadas do Funky e do primeiro lote do Cranky, catálogo privado draft-05 e relatório 20. Revisão humana pendente; demais textos do Cranky e campanha continuam abertos.
- ROM, executável habitual e saves pessoais preservados; sem novas instalações.

## 2026-11-06 — Quatro falas do Funky em PT-BR

- Integradas as quatro mensagens inglesas identificadas do Funky no piloto separado. Preservados Funky Kong, Jumbo Barrel, tom descontraído e a restrição de transporte a lugares já visitados.
- Mantidos ponteiros, tamanhos, linhas, terminadores e paridades. Reutilizada a fonte da Candy sem novos glifos; composição das regiões rejeita sobreposições.
- Trinta e dois testes passaram. Comparação individual das quatro falas: áudio e WRAM inteira iguais ao original, com diferenças visuais apenas no diálogo. Capturas legíveis e sem cortes.
- Regressão da Candy, menus e entrada da fase passou; um ciclo Candy/reinício coincidiu entre aplicativo, runner e disco, em perfis de QA isolados.
- Criados galeria privada, catálogo draft-04 e docs/19-FUNKY-PT-BR.md. ROM, executável habitual e saves pessoais preservados; revisão humana do Funky e campanha continuam pendentes.

## 2026-11-06 — Prévias da Candy aprovadas pelo usuário

- O usuário leu as oito prévias e aprovou todas. Registrado o aceite da redação e da leitura nas capturas em P19/P20 e no relatório da Candy.
- Próximo bloco: falas do Funky Kong, preservando nomes, Jumbo Barrel e instruções de transporte.
- Atualização documental, sem alterações no jogo ou novos testes. Leitura ao vivo, campanha e demais textos não foram validados por esse aceite.

## 2026-11-06 — Oito falas identificadas da Candy em PT-BR

- Traduzidas as seis mensagens de revisita, somando oito falas identificadas. Mantidos Candy Kong, Honey Kong, placa do local, tom e sentido das instruções.
- Preservados tamanhos, linhas, terminadores e ponteiros. Preenchimento lateral conserva a paridade das novas linhas; adicionado é em código ausente dos blocos ingleses identificados.
- Vinte e seis testes Python passaram. As oito falas foram comparadas individualmente no renderizador e inspecionadas em capturas; áudio igual, mudanças visuais só no texto e WRAM integralmente igual nas seis novas mensagens.
- Regressão de menus/entrada da fase e um par Candy/reinício passaram. O diagnóstico para escolher cada mensagem existe somente no runner sem janela; não altera o sorteio no aplicativo.
- Criados galeria privada de leitura e docs/18-CANDY-FALAS-COMPLETAS.md; Notion atualizado. ROM, executável habitual e saves pessoais preservados. Revisão humana, campanha e tradução integral continuam pendentes.

## 2026-11-06 — Primeiras falas da Candy em PT-BR

- Integradas apresentação e instrução de salvamento no build PT-BR separado, preservando Candy Kong, a placa do local, ponteiros e tamanhos de 46/72 bytes.
- Fonte de diálogo Rev 1 localizada e glifos á/ê/ó adicionados em três códigos ausentes dos blocos ingleses identificados. Outros idiomas e acentos ainda precisam de revisão.
- Capturas nativas conferidas: alterações visuais somente na faixa das falas. WRAM idêntica fora das palavras de alinhamento do texto; áudio idêntico. O caminho de centralização executa 19 instruções adicionais, sem mudar o relógio do jogo.
- Vinte testes Python passaram. Regressão de menus e entrada da fase aprovada; um par Candy/reinício passou entre aplicativo, runner e disco em perfis QA.
- Criado Testar falas da Candy.cmd para prévia direta sem saves. Abertura normal do piloto continua com seu perfil próprio; ROM, executável habitual e saves pessoais preservados.
- Adicionado docs/17-CANDY-PT-BR.md e atualizado o Notion. Duas falas do lote inicial estão no piloto e dez continuam em rascunho; aceite humano, campanha e tradução completa seguem pendentes.

## 2026-11-05 — Primeiro piloto PT-BR dos menus

- Localizados gráficos/tilemaps da seleção de jogo e jogadores e confirmado o ponteiro da fonte Rev 1. Fonte, dados e regiões são conferidos contra a ROM exata, sem assumir os offsets v1.0.
- Criado build separado e launcher Testar DKC - PT-BR.cmd, com cinco rótulos traduzidos e glifos Ã/Ç. Os desenhos dos Kongs e todas as regiões do inventário de nomes/falas ficaram preservados.
- As alterações são aplicadas em cinco regiões de dados da cópia em memória; ROM do disco, código do cartucho, AOT e executável habitual permanecem intactos. O piloto tem perfil de save próprio.
- Doze testes Python passaram. Nos quadros 1.700/2.300, estado e áudio coincidiram, com diferenças visuais apenas nas regiões previstas. No quadro 4.800, a imagem da fase também coincidiu.
- Um par Candy/reinício passou no build final entre aplicativo, runner e disco, em perfis de QA. Capturas finais inspecionadas; tipografia e leitura ao vivo aguardam o usuário.
- Adicionado docs/16-PILOTO-PT-BR.md e atualizado o Notion. Os 12 rascunhos de falas ainda não estão no jogo; demais textos, outros acentos, campanha e PT-BR completo continuam pendentes.

## 2026-11-05 — Preparação PT-BR com nomes preservados

- Usuário autorizou começar a tradução com cuidado para preservar nomes importantes e contexto; política registrada em D012 e localization/pt-BR/policy.json.
- Leitor próprio, sem escrita na ROM, identificou quatro regiões da Rev 1 e extraiu 346 registros privados: 50 rótulos de mapa, 47 de elenco, 32 de créditos e 217 falas. Inventário parcial; menus e textos gráficos ainda não localizados.
- Preparados 12 rascunhos privados de Cranky, Funky e Candy. Os rótulos do mapa permanecem originais; fonte, acentos, layout e sentido em tela ainda exigem revisão.
- Verificador de nomes/identidade passou no catálogo e seis testes sintéticos passaram. Hashes da ROM e do executável preservados; sem acesso aos saves nem instalação nova.
- Adicionado docs/15-PT-BR.md e atualizada a área exclusiva do Notion. Campanha continua pendente; o executável jogável não recebeu tradução nesta etapa.

## 2026-11-05 — Modos de tela aprovados e próxima etapa

- Usuário confirmou o funcionamento da versão e46f8f1 após a inclusão de preencher/4:3 e tela cheia adaptável. P17 aceita no teste relatado.
- Próxima etapa organizada: campanha e saves com progresso real, incluindo transições, mortes, bônus, chefes e carregamento após reabrir, antes de PT-BR.
- Roteiro acrescentado ao plano de validação e referência atualizada no README, pendências e Notion. Nenhuma nova execução funcional ou alteração no executável nesta atualização documental.
- O aceite não informa campanha completa nem comprova funcionamento em todos os monitores ou computadores.

## 2026-11-05 — Imagem adaptável e piscadas resolvidas

- Usuário confirmou que a tela parou de piscar após a correção anterior.
- Modo preencher como padrão: usa toda a área da janela sem cortar o framebuffer. Em formatos diferentes de 4:3, a imagem fica esticada. F6 alterna com a proporção original.
- F11 alterna tela cheia sem moldura, consultando o monitor atual e suas dimensões. Ao sair, restaura a janela; mudanças de monitor/resolução reajustam a apresentação. Nenhuma mudança na resolução do sistema ou velocidade do jogo.
- Testes gráficos em oito tamanhos passaram, incluindo widescreen, ultrawide, retrato e 1×1; mantidos isolamento fora da tela, preto real e verificação de recursos GDI.
- Teste nativo com janelas ocultas passou por 20 ciclos de tela cheia/reajuste/restauração em cada monitor conectado. Boot de 600 quadros no aplicativo preservou os hashes de imagem e WRAM da referência.
- Guias, pendências e Notion atualizados. Teste visual dos novos modos e cobertura em outros computadores permanecem pendentes. Nenhuma instalação nova ou acesso aos saves pessoais nesta rodada.

## 2026-11-05 — Correção da apresentação da janela

- Usuário confirmou os saves e relatou piscadas pretas rápidas na abertura e em todas as fases.
- Removida a limpeza preta direta na janela. Fundo e imagem agora são compostos em memória e apresentados juntos; preservados 4:3, transições reais e alvo de 60,0988 Hz.
- Testes GDI passaram: destino isolado durante composição, equivalência RGB em seis tamanhos, carregamento, preto real e 500 redimensionamentos sem vazamento de objetos.
- Sete testes de IO e três pares Candy/reinício passaram novamente. Framebuffer e WRAM da janela coincidiram com o runner na sequência de 5.400 quadros. Saves pessoais e backup permaneceram idênticos.
- Smoke de agendamento de 600 quadros com janela oculta: média 16,638 ms, p95 17,945 ms e zero overruns após aquecimento. Não constitui medição visual do monitor.
- Adicionado docs/14-APRESENTACAO.md e atualizada a cópia no Notion. Aguardando teste humano para confirmar o desaparecimento das piscadas; sem nova instalação.

## 2026-11-05 — Saves da Candy persistentes

- Integrado o módulo MIT desktop_sram da base fixada, com adaptador Rev 1, tamanho de SRAM conferido, backup no início da sessão e um único processo gravador por perfil.
- Dados pessoais em data/usa-rev1/saves/ no E:, fora de build/. Falhas detectadas preservam o arquivo anterior e pausam a janela para retry; o fechamento normal tenta concluir a escrita.
- Jogar DKC.cmd e o launcher antigo agora iniciam pelo menu normal, permitindo escolher o arquivo salvo. Atalhos de entrada direta permanecem separados dos saves pessoais.
- Três repetições de salvar na Candy e carregar em processos novos passaram, comparando aplicativo, runner e disco. Nenhum snapshot foi usado; o cenário de QA usa o primeiro arquivo a 00:00 / 00% e entrada controlada na Candy.
- Sete testes de arquivos passaram, incluindo falha de escrita/backup, tamanhos incorretos, exclusão de outro gravador e diretório Unicode.
- Replay de boot preservado; smoke de agendamento com SRAM ativa manteve 60,0988 Hz. Nenhuma ferramenta nova instalada e nenhum dado de QA copiado para o perfil pessoal.
- Adicionado docs/13-SAVES.md com instruções e limites. Save states, campanha completa e PT-BR permanecem nas etapas posteriores.

## 2026-11-04 — Fluidez confirmada pelo usuário

- Após disponibilizar a correção de cadência, o usuário confirmou que o jogo agora está funcionando perfeitamente em seu teste.
- Registrado o aceite do ajuste de fluidez e mantida a versão 6b2b5b9 como base de trabalho, sem novas alterações no executável.
- Campanha completa, persistência e demais critérios de validação permanecem nas etapas próprias; esse retorno não informa uma cobertura de campanha.

## 2026-11-04 — Correção de cadência e varredura das entradas

- Usuário relatou boa fluidez nas primeiras fases e engasgos após a chuva, na primeira caverna; pediu conferir as seguintes sem acelerar o jogo.
- Reproduzida cadência irregular na janela. Implementados waitable timer de alta resolução, retomada sem rajada de compensação e evento de conclusão da fila de áudio.
- Mantidos alvo de 60,0988 Hz, clocks do cartucho, áudio, física e 39 variantes AOT.
- Em dois testes de 900 quadros na caverna, p95 de intervalo caiu de 30,796 para 17,417 ms; conclusões após o prazo passaram de 175 para zero, com a mesma cadência média.
- Executadas e inspecionadas 40 entradas principais e de chefes; 12.000 amostras de cálculo abaixo de 16,639 ms. Nove cenas receberam recaptura antecipada para não confundir retorno ao mapa com a sala testada.
- Três regressões de boot idênticas; framebuffer e WRAM da janela coincidiram com o runner. Caverna com 1.803 registros de diagnóstico acumulados preservou o relatório completo.
- Adicionados scripts/profile_rev1_levels.py, docs/12-FLUIDEZ.md e CSV de medidas. A varredura cobre trechos iniciais, sem declarar campanha ou fases inteiras validadas.

## 2026-11-04 — Versão com janela para o primeiro teste

- A pedido do usuário, criado host Windows com apresentação GDI em 4:3, teclado e saída de áudio WinMM, sem instalar dependências.
- Compartilhada a rotina de execução/áudio com o runner automatizado. Regressões de 600 e 4.800 quadros repetiram todos os campos dos relatórios da base anterior.
- Acrescentada abertura por Jogar DKC - Teste.cmd e opção --jungle, que reproduz os botões até a fase e entrega o controle ao jogador.
- Processo iniciado e janela de controle exposta após a preparação. Captura automática falhou com FrameArrived timed out e window capture timed out; avaliação visual, sonora e de gameplay ao vivo permanece com o usuário.
- Criado docs/11-TESTE-INTERATIVO.md com controles e limites. Sem saves, controle físico ou tela cheia; candidata de 55 variantes permanece desativada.

## 2026-11-04 — Primeiro protótipo com a USA Rev 1 disponível

- Pedido do usuário de começar com a ROM existente registrado em D011, substituindo D002. A entrada ativa é USA v1.1 (Rev 1), com tamanho e SHA-256 exatos; não houve conversão para v1.0.
- Criados perfil de ROM, configuração própria de vetores, geração privada, host sem janela, alvo CMake, script de build e receita de botões até Jungle Hijinxs.
- Reutilizados gerador/runtime fixados e adaptadores genéricos do DKC1Recomp, sem alterar seu perfil v1.0. Aviso MIT do host preservado; nenhuma ferramenta nova instalada.
- Geração padrão: 39 variantes AOT, 29 entradas distintas de dispatch e interpretação de apoio. Compilação Windows x64 concluída com MSVC, CMake e Ninja no E:.
- Três replays independentes de 600 quadros produziram os mesmos hashes de framebuffer, WRAM, VRAM e cadeia de áudio. Imagens do boot e da abertura foram inspecionadas; entrada automatizada na primeira fase aos 4.800 quadros repetida em novo processo.
- A entrada Rev 1 passou no verificador; a v1.2 foi rejeitada pelo verificador e pelo host antes de executar.
- Candidata com 55 variantes divergiu da base em WRAM e áudio. Foi retirada da configuração padrão; investigação permanece aberta, sem causa atribuída.
- Acrescentado docs/10-USA-REV1-BRINGUP.md com comandos, identidades, hashes e limites. Documentação e área exclusiva no Notion atualizadas para o novo escopo.
- Ainda sem sessão interativa, reprodução audível validada, persistência ou cobertura de campanha. Tradução PT-BR e experiência de aplicativo continuam após estabilização.

## 2026-11-04 — Revisão final do Notion e início técnico

### Revisado e iniciado

- Lidas as 11 páginas do projeto no Notion, sem truncamento; atualizados o estado atual e o roteiro para iniciar a preparação técnica.
- Acrescentadas pendências explícitas de campanha completa, tradução PT-BR e aplicativo Windows, mantendo suas dependências.
- Confirmado pelo usuário que a ROM USA v1.0 ainda não está disponível; geração e gameplay continuam aguardando essa entrada.
- Fixada a base limpa na tag v0.0.17 e inicializadas as revisões correspondentes dos submódulos.
- Criados config/upstream.lock.json e scripts/check_project.py para repetir a verificação dos commits, da ROM e das ferramentas sem alterar os arquivos de jogo.
- Registrada a orientação de instalar novas ferramentas no E:. A instância de BuildTools iniciada no C: foi removida pelo desinstalador oficial com saída 0; a reinstalação foi direcionada ao E:.

### Validação realizada

- O verificador confirmou os três commits e identificou a ROM v1.2 como não suportada, retornando código 1 pelos pré-requisitos pendentes.
- Sintaxe do script e estrutura JSON do lock conferidas; nenhuma geração do jogo foi iniciada.
- Instalação no E: concluída com saída 0 e sem reinicialização exigida; a antiga pasta principal do BuildTools no C: foi removida.
- MSVC, CMake 3.31.6-msvc6 e Ninja 1.12.1 conferidos no E:. Programa mínimo com o SDK compilado e executado com sucesso.
- SDK 10.0.26100.0 e instalador compartilhado da Microsoft permaneceram no C: e não foram apagados manualmente.
- Suíte pública: 303 testes, 2 erros e 10 skips. Os erros dependem de cc e flags GCC/Clang/sanitizers; a suíte não foi declarada aprovada.
- O pré-flight final confirmou commits e ferramentas, retornando saída 1 somente pela ausência da ROM USA v1.0. Logs completos em evidence/2026-11-04/environment/.

## 2026-11-04 — Meta final de PT-BR e aplicativo Windows

- Registrada a orientação do usuário: estabilizar e validar o port antes de traduzi-lo para PT-BR.
- Definida a experiência desejada de abrir o executável e jogar, sem comandos ou seleção repetida de ROM no uso habitual.
- Acrescentados marcos de tradução e empacotamento e critérios de campanha, localização, regressão e abertura direta.
- Preparação única dos dados, instalador ou pacote portátil permanecem propostas técnicas; o formato final não foi escolhido.
- Atualização documental, sem alterações no código do jogo, traduções aplicadas ou novos testes funcionais.

## 2026-11-04 — Criação do repositório público

### Realizado

- Criado o repositório público [rya3n/donkey-kong-country-pc](https://github.com/rya3n/donkey-kong-country-pc), conforme pedido expresso do usuário.
- Publicado o conjunto inicial com README, log, nove documentos técnicos e .gitignore.
- Adicionadas exclusões para ROMs, saves, arquivos gerados, builds, downloads, runtime e clone independente do upstream.
- Movidos os links do Notion privado do README para .project-local.md, mantido somente no computador.
- Mantidos os créditos e a identificação do DKC1Recomp como base de referência.

### Verificado

- Primeiro commit enviado para main: 2b6e933c149225e40ecb614b104749ce581af150.
- A API do GitHub confirmou visibilidade pública e retornou a árvore completa com os 12 arquivos selecionados, sem arquivos adicionais.
- A conferência prévia não encontrou padrões de credenciais, links privados do Notion ou caminhos pessoais nos arquivos selecionados; git diff --cached --check passou.

### Estado técnico

Esta publicação organiza o projeto e não representa uma versão jogável produzida por nós. A ROM USA v1.0, a escolha da revisão de código e o ambiente C/CMake continuam pendentes.

## 2026-11-04 — Avaliação de ferramentas para eficiência

### Analisado

- Revisões identificadas dos seis repositórios sugeridos, com leitura de documentação e arquivos selecionados de requisitos e implementação.
- Adequação ao port nativo, sobreposição entre coleções de skills e custo de instalação, indexação e manutenção.
- Node 24.18.0, npm 11.16.0 e uv encontrados na sessão; a presença das ferramentas não comprova compatibilidade dos plugins.

### Registrado

- Recomendação de consulta seletiva a agent-skills e ECC, com pilotos separados para context-mode e Graphify.
- Uso de Cloudflare em auditorias delimitadas e de Playwright em alvos web, conforme necessidade.
- Plano de comparação com perguntas fixas, qualidade das respostas e custo total, sem assumir os percentuais divulgados pelos autores.

### Limites

- Nenhuma nova ferramenta ou skill instalada; nenhum hook ou configuração global alterado.
- Nenhum benchmark desses projetos foi executado localmente. As recomendações permanecem propostas.
- O relatório foi acrescentado a Ferramentas e referências e sua cópia no Notion foi atualizada.

## 2026-11-04 — Documentação inicial

### Adicionado

- Índice principal e nove documentos sobre visão, diagnóstico, arquitetura, ambiente, validação, etapas, decisões, créditos e ferramentas.
- Este log de atualizações, solicitado pelo usuário.
- Registro dos seis repositórios sugeridos pelo usuário, com finalidade possível e estado de adoção.
- Área privada exclusiva do projeto no Notion, com nove documentos e o log como subpáginas; conteúdo e vínculo com a página principal conferidos por leitura.

### Decidido

- Priorizar documentação antes de retomar implementação e publicação.
- Adotar USA v1.0 como primeira ROM de trabalho, conforme escolha expressa do usuário.
- Manter a documentação do Donkey Kong Country separada de outros projetos.

### Verificado

- A ROM local possui 4.194.304 bytes, revisão interna 2 e checksum calculado `0x2BCC`, igual ao armazenado.
- O SHA-256 do ZIP oficial Windows v0.0.17 corresponde ao digest divulgado na API do GitHub.
- Os 20 arquivos listados no `BUILDINFO.json` do pacote extraído conferem em tamanho e SHA-256. Isso comprova integridade em relação ao manifesto, não funcionamento do jogo.
- O clone local e o executável distribuído apontam para commits diferentes; a divergência foi documentada.
- Os 11 arquivos Markdown locais foram conferidos quanto a links internos, fechamento de blocos de código e caracteres de substituição: dez links locais encontrados, sem erros nesses critérios.
- A página principal e as dez subpáginas do Notion foram recuperadas pela conexão e pertencem à área exclusiva do projeto. A aparência visual no aplicativo não foi inspecionada.

### Pendente

- Disponibilizar localmente a ROM USA v1.0 compatível.
- Confirmar e preparar o ambiente de compilação C/CMake.
- Selecionar uma revisão de código e engine para uma compilação reproduzível.
- Gerar código, compilar e executar a validação funcional.
- Criar o repositório público, após a etapa de documentação.

## 2026-11-04 — Preparação inicial do projeto

### Realizado

- Inspeção da pasta: encontrada uma ROM com nome indicando USA v1.2.
- Pesquisa de bases públicas e escolha do DKC1Recomp como caminho inicial de integração.
- Download do clone e inicialização dos submódulos `snesrecomp` e `recomp-net`.
- Download e extração do pacote oficial Windows x64 v0.0.17.
- Execução da suíte pública Python do clone: `Ran 251 tests`; resultado `FAILED (errors=10, skipped=14)`. Os erros exibidos apontaram executáveis de compilação ausentes. A saída completa não foi arquivada; o diagnóstico preserva esse limite.
- Tentativa de acesso ao GitHub pelo navegador encerrada pela ferramenta, que não conseguiu determinar a URL atual com segurança. Nenhum repositório foi criado.

### Não realizado nesta etapa

A ROM v1.0 não estava disponível. Não houve geração de código do jogo, compilação própria ou execução de gameplay.

## Como registrar as próximas atualizações

Cada entrada deve informar mudança, verificação e pendência de forma separada. Use a data real da execução; inclua commit, versão, comando e caminho da evidência quando forem relevantes. Para um resultado que não foi executado, use “planejado” ou “pendente”. Corrija um registro equivocado com uma entrada de correção identificável.

Modelo para copiar:

```text
AAAA-MM-DD — título da atualização
Mudança: o que foi alterado e por quê.
Identidade: commit do projeto, commit da engine e hash do executável, se aplicável.
Verificação: comando, resultado e evidência salva.
Limite: cenas, plataformas ou condições ainda não verificadas.
Próximo passo: ação concreta e seu pré-requisito.
```

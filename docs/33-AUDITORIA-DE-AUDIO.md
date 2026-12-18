# Revisão de áudio da v0.1.0-beta.1

Revisão de 16/12/2026 sobre o [código da beta](https://github.com/rya3n/donkey-kong-country-pc/tree/8575cd2). O objetivo foi procurar estalos após a [correção na troca de notas](32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#estalos-na-troca-de-notas) e separar falhas na geração do som de atrasos na reprodução pelo Windows.

**Resultado da beta publicada.** A campanha chegou aos créditos e voltou ao título. A saída do Windows ainda apresentou interrupções curtas na visita à Candy e no primeiro bônus de Jungle Hijinxs (DKC-BUG-8). A [correção posterior](#correção-no-windows) eliminou os cortes nas capturas em janela, a [escuta da Candy](#escuta-da-candy) passou em 17/12 e a [investigação dos saltos e do primeiro bônus](#investigação-independente-e-correção-do-buffer-síncrono) localizou e corrigiu ~50,7 ms de atraso estacionário no buffer síncrono do motor.

## Sinal gerado pelo jogo

O [roteiro principal](../recipes/usa-rev1/campaign-to-ending-title.inputs) percorreu 254.444 quadros. Imagem, WRAM, VRAM e SRAM finais coincidiram com a referência de 10/12/2026. A cadeia de áudio da beta foi `995a9a71b0016c780f82b3511152001da59feb451f5d90b293f519c48b9a4ef8`. A reabertura em processo novo chegou à entrada 22 em 4.801 quadros. Save e backup preservaram o SHA-256 `f51056fe…`.

Nas 12 rotas, cada captura coincidiu com a cadeia de áudio informada pelo jogo. Não houve descartes, valores nos limites de 16 bits ou silêncios abruptos pelo critério abaixo. Em cada início, o núcleo registrou uma única falta de amostras, no primeiro quadro inteiramente silencioso.

O detector marcou seis posições na campanha. A tabela agrupa as que estão próximas. Os pontos de Temple Tempest têm maior amplitude e merecem atenção em uma escuta dirigida.

| Cena | Quadros | Posições |
| --- | --- | ---: |
| Abertura | 800 | 1 |
| Forest Frenzy | 74.470 e 74.474 | 2 |
| Temple Tempest | 81.759 e 81.763 | 3 |

Aplicando o mesmo detector aos primeiros 15.500 quadros antes e depois da correção, os picos isolados caíram de 200 para 1. Nos primeiros 750 quadros a queda foi de 19 para zero. O candidato no quadro 800 tem forma semelhante à de outro trecho da música, com correlação de 0,9825. Não há confirmação de estalo audível nesse ponto.

As onze rotas complementares somaram 171.679 quadros, com trechos iniciais em comum. A entrada e a saída dos nove bônus de Kongo Jungle foram verificadas no registro de cada rota. As outras duas rotas cobriram a Candy por atalho e o fim de partida até o título. Além do quadro 800, o detector marcou o quadro 7.999 nas duas rotas de Jungle Hijinxs e três pontos no fim de partida. São locais para escuta caso haja novo relato.

## Como conferir uma captura

O [analisador](../scripts/audit_pcm.py) usa Python com NumPy. Essa dependência serve apenas para a análise. Use um perfil de QA separado e mantenha as capturas em `evidence/`, fora do Git.

1. Na cópia de diagnóstico, registre a saída de `RtlRenderAudio` em ordem, em PCM estéreo intercalado de 16 bits com sinal, little-endian, 32.040 Hz, sem cabeçalho.
2. Grave um CSV com as colunas `frame,samples`, começando no quadro 1, sem saltos. Cada linha informa a quantidade de **pares estéreo** do quadro. As colunas opcionais `dropped,audible,underflow` guardam os totais acumulados de descartes, descartes audíveis e faltas de amostras no núcleo.
3. Execute o comando abaixo na raiz do repositório, ajustando os caminhos para o par de arquivos. Confira se `frames` e `audio_chain_sha256` coincidem com o relatório da mesma execução. Um hash igual confirma a integridade da captura.

```powershell
python scripts/audit_pcm.py evidence/qa/audio.csv evidence/qa/raw.pcm
```

O relatório localiza picos curtos que se afastam da curva e retornam ao sinal. Também sinaliza trechos de pelo menos 32 pares quase silenciosos entre duas bordas abruptas com som ativo. Os quadros começam em 1 e os pares em 0. Efeitos de percussão podem gerar alertas e cortes suaves podem passar despercebidos. A contagem usa um método diferente do filtro de 11 kHz da revisão anterior.

## Reprodução no Windows

As cópias instrumentadas repetiram comandos gravados em janelas ocultas, com o alvo de 60,0988 Hz. A comparação considerou a rampa inicial de 160 pares. A captura digital a 48.000 Hz isolou o processo do jogo. O início depende do instante de conexão e os últimos 100 ms foram excluídos da busca por falhas internas.

O registro da fila indica quando o Windows já devolveu todos os blocos antes do próximo envio. Para conferir o efeito na saída, comparamos o alinhamento do som antes e depois de uma pausa com o sinal enviado ao Windows. Uma pausa da própria música preserva esse alinhamento. A escuta no equipamento do jogador continua necessária para confirmar o que se ouve.

Enquanto a campanha rodava em outro processo, as seis janelas de teste produziram áudio idêntico à referência antes do envio ao Windows. Contamos as vezes em que a fila estava vazia no instante de enviar um bloco, após o arranque. Vários envios seguidos podem corresponder à mesma interrupção.

| Trecho | Quadros da rota | Envios com fila vazia |
| --- | --- | ---: |
| Abertura e menus | 1–2.600 | 0 |
| Primeiro bônus de Jungle Hijinxs | 7.391–8.235 | 5 |
| Cranky até Reptile Rumble | 13.401–15.850 | 0 |
| Funky | 24.501–26.150 | 0 |
| Candy pelo mapa e continuação | 34.351–37.350 | 1 |
| Fim de partida | 8.961–12.085 | 0 |

Na rota da Candy, a fila esvaziou no quadro 34.921. O som capturado se deslocou em 962 pares a 48 kHz, cerca de 20 ms. O registro do save aparece imediatamente antes da fila vazia. O quadro 35.218 marca o fim do roteiro usado para conferir o save. A saída da Candy ocorreu no quadro 35.370 e o teste terminou na entrada `0xED`.

## Teste controlado do relógio

No [laço do Windows](../runner/desktop_win32.c), se o trabalho termina após o próximo prazo, o relógio espera mais um período inteiro a partir do fim do quadro. O protótipo privado usou o maior valor entre o fim do trabalho e o início real do quadro mais um período. O alvo permaneceu em 60,0988 Hz.

Repetimos os mesmos 845 quadros do bônus na ordem beta, protótipo, protótipo, beta. A cópia de QA prolongou o trabalho para pelo menos 17,1 ms em três grupos de cinco quadros, começando nos índices locais 250, 465 e 730, a partir de zero. A mediana considera os quatro intervalos internos de cada grupo, 12 por execução.

| Relógio | Mediana entre apresentações | Mediana de espera | Envios com fila vazia em toda a execução |
| --- | --- | --- | --- |
| Beta | 34,32 e 34,09 ms | 17,10 e 16,87 ms | 11 e 41 |
| Protótipo | 17,17 e 17,19 ms | 0,008 ms nas duas | 0 e 0 |

A segunda execução da beta também sofreu atrasos fora dos grupos. Os totais por execução dependem da carga da máquina. O áudio enviado, a imagem final, a memória de trabalho e o save foram idênticos nas quatro execuções.

Ainda houve 170 pares quase silenciosos no primeiro ensaio do protótipo, com deslocamento de 210 pares (4,38 ms) na saída. Com sobrecarga mais forte, de aproximadamente 30 ms por quadro, a fila chegou a esvaziar em ambas as versões. A mudança isolada no relógio reduziu a espera, mas não garante som contínuo sob carga.

Na Candy, sem atrasos artificiais, o protótipo também perdeu a reserva no quadro 34.920. O deslocamento foi de 19 ms. O trecho entre o fim do núcleo e a apresentação, que inclui a gravação, consumiu 24,71 ms na beta e 41,19 ms no protótipo nesse quadro. As duas execuções terminaram com a mesma imagem, memória de trabalho e save.

## Repetição sem a campanha em paralelo

- **Candy pelo mapa.** A medição isolada de `Rev1SavesFlush` confirmou a escrita no quadro 34.920. Ela durou 23,35 ms. Os intervalos de apresentação foram 43,54 e 31,04 ms, incluindo uma espera adicional de 17 ms no segundo quadro. O alinhamento mudou em 1.482 pares (30,88 ms) e houve dois trechos quase silenciosos nesse intervalo. A fila não chegou a ser observada vazia nessa repetição.
- **Primeiro bônus.** O trabalho de um quadro levou 17,72 ms e o seguinte esperou 17,05 ms. Perto de 4,65 s da captura, o som se deslocou em 371 pares (7,73 ms). Houve outra pausa suspeita perto de 11,41 s, com alinhamento menos confiável.
- **Atalho da Candy.** Na cópia aprovada (`6d1c7c43…`), os 1.700 quadros após a preparação de 4.800 terminaram na entrada `0xFA`. A correlação com a referência superou 0,9999 nos dois canais. Duas execuções anteriores com carga concorrente tiveram pequenas descontinuidades. O atalho não cobre o retorno ao mapa.

Passaram 81 testes Python e três testes nativos. Registros, cópias instrumentadas e capturas permaneceram privados em `evidence/2026-12-15/` e `evidence/2026-12-16/auditoria-beta/`.

## Correção no Windows

Em 16/12/2026, a primeira tentativa de correção ainda gerou um deslocamento de 9 ms quando o disco levou 48,70 ms para salvar. A versão seguinte separou a gravação do processamento de áudio.

- O [relógio](../runner/frame_clock.h) mantém a linha de tempo de 60,0988 Hz. Se um quadro consome o período inteiro, ele libera o próximo sem esperar mais um período. Recupera atrasos pequenos em passos de até 1/16 de período, cerca de 1,04 ms, sem adiantar o jogo em relação ao alvo. Se o atraso chega a dois períodos além do próximo prazo, reinicia a contagem.
- A [janela](../runner/desktop_win32.c) envia o som antes de solicitar a [gravação em segundo plano](13-SAVES.md). O disco recebe uma cópia da SRAM. Uma nova alteração ou o encerramento aguarda a gravação anterior. O bloqueio do perfil, o backup e a substituição atômica continuam ativos.
- O Windows recebe cinco blocos juntos ao iniciar ou retomar o áudio. Os quatro blocos em reserva representam cerca de 66,6 ms, acréscimo nominal de 33,3 ms sobre a beta. Essa margem afeta o som. A leitura do controle continua a cada quadro.

### Escolha da reserva

Com três blocos de reserva, o primeiro bônus teve uma pausa de 2,75 ms após um intervalo de 53,45 ms entre apresentações. Um atraso isolado em outra execução passou com as duas reservas. Para repetir o problema, o teste atrasou o início em 31,3 ms e manteve pelo menos 15,65 ms de trabalho nos índices locais 60, 160, 260, 360, 460, 560, 660 e 760 do bônus.

Com três blocos em reserva, a fila esvaziou no índice 660 e a captura mostrou um deslocamento interno de 426 pares. Com quatro, o alinhamento se manteve nos oito atrasos. As cópias que simulam atrasos ficaram restritas à pasta de evidências.

### Validação da correção

Em perfil separado no Windows, repetimos a Candy e o bônus com e sem outro processo executando o jogo. As quatro capturas mantiveram o alinhamento no trecho crítico. Nenhum envio encontrou a fila vazia após a preparação. Os pares PCM enviados, imagem final, WRAM e SRAM coincidiram com as referências da beta. Os números abaixo são o menor coeficiente de correlação dos dois canais na parte alinhada de cada captura.

| Trecho | Quadros | Sem outra execução | Com outra execução |
| --- | ---: | ---: | ---: |
| Candy pelo mapa e saída até `0xED` | 3.000 | 0,999942 | 0,999665 |
| Primeiro bônus de Jungle Hijinxs e volta a `0x08` | 845 | 0,999949 | 0,999949 |

No quadro 34.920, a entrega da cópia do save levou 0,2091 e 0,0383 ms na janela. Esses valores medem a solicitação. A escrita física termina em segundo plano. O deslocamento no ponto da gravação passou de 30,88 ms para zero nos dois ensaios. O backup e o save de 2.048 bytes coincidiram ao reabrir pelo menu automatizado em processo novo, na Candy (`0xFA`).

O executável sem instrumentação extra (`b03fcbcf2778c5ad386728ebd47d4ecd7fe9439ed24992b9f3655d90e2a68aa2`) também passou na abertura de 750 quadros e no atalho da Candy por 1.700 quadros após a preparação. Passaram 84 testes Python e quatro nativos, incluindo encerramento com escrita pendente, ordem de duas gravações, falha e nova tentativa.

**Limites.** A campanha inteira foi verificada na beta anterior. A correção foi testada nos trechos acima. Pausas maiores que a reserva ainda podem causar cortes.

## Escuta da Candy

Em 17/12/2026, Ryan confirmou que salvou na Candy e voltou ao mapa sem ouvir estalos. A escuta desse trecho de V17 foi aprovada na cópia `b03fcbcf…` de `c0922ec`. O teste usou perfil separado, com áudio ativo e encerramento normal após 3.322 quadros.

O relato confirma o percurso. O registro mostra a carga do save e nenhuma nova escrita. O arquivo e o backup permaneceram iguais. A validação de escrita com dados alterados consta nos testes anteriores.

## Saltos e primeiro bônus

Em 17/12/2026, uma cópia instrumentada de `c0922ec` reproduziu 845 quadros da rota do primeiro bônus, da entrada 22 até a sala 6 e o retorno à entrada 8. O PCM enviado coincidiu byte a byte com a referência. A correlação com a captura do processo a 48 kHz superou 0,9999 nos dois canais. Não foram detectados cortes internos no bônus ou nos saltos.

Para cada salto em Jungle Hijinxs, repetimos a mesma sequência até o comando e comparamos o som com uma execução sem aquele pulo. Estimamos a aterrissagem pelo retorno da coordenada vertical observada em memória ao valor de repouso. Medimos a primeira diferença de áudio acima de 50 unidades em qualquer canal e alinhamos o PCM com a captura usando correlação e os horários dos pacotes do Windows.

| Salto | Do retorno ao chão à diferença no PCM | Do fim da apresentação do quadro à diferença na captura |
| --- | ---: | ---: |
| Quatro longos, botão por 13 quadros | 84–93 ms | 181–189 ms |
| Um curto, botão por um quadro | 109 ms | 212 ms |

A diferença surgiu após a descida. O evento exato do jogo que dispara o som ainda precisa ser identificado. Cerca de 96 a 103 ms do intervalo ocorreram entre o áudio gerado e a saída digital. A medição em janela oculta exclui a latência física do monitor e dos fones. Antes de alterar a reserva de áudio, comparar o momento do efeito com uma referência independente. Evidências privadas em `evidence/2026-12-17/saltos/`.

### Investigação independente e correção do buffer síncrono

Em 17/12/2026, o rastreamento em 65816/SPC700 na ROM USA Rev 1 e a comparação com duas referências independentes do SNES — **`bsnes-mercury v094 (Accuracy)`** (32.040,5 Hz nativos, `60,098812 Hz`) e **`Snes9x 1.63`** (32.040,0 Hz nativos), com WRAM 100% idêntica entre si e física (`vert`, `horiz`, `entrance`) idêntica quadro a quadro ao port — esclareceram a origem do efeito, a diferença de 180,5–212,4 ms e o comportamento do primeiro bônus.

1. **Evento que dispara o efeito sonoro.** Donkey Kong não emite som na decolagem (`CODE_BEA7D6` em `$BE:A7D6` define `YSpeed = $0700` sem escrever nas portas da APU; diferença PCM zero durante todo o arco aéreo nas três implementações). O efeito medido é o **SFX `$64` (`DKLand`, Voz 5, `X = $0564`)**, disparado pelo script de animação `DATA_BEA6A9` (`$BE:A6F3 → $BE:A6F6`) ao detectar o solo (`$0012A7 & 1`) via `CODE_BEA737` → `$BF:FB32` (deslocado `+$29` na Rev 1 em relação à v1.0 `$BF:FB09`) → `CODE_8AB1AA` (`$2140–$2142`). No SPC700 (`ARAM $25AE`, `SRCN = $01`, Timer 0 `$FA = $64` = 400 pares = 12,48 ms, tempo SFX `$2A = $A0`), `CODE_1173` inicia a duração da Voz 5 em 2 ticks de SFX e toca uma sequência de 3 notas: pré-impacto suave (`VOL = $05/$05`, pico ~500, detectado por `diff > 50`), impacto principal (`VOL = $50/$50`, 16× mais alto, pico ~8.190, sincronizado com o agachamento `$0178`) e cauda (`VOL = $0A/$0A`). A pose visual de aterrissagem (`$0174`) aparece na tela um quadro depois (`f_anim + 1`), pelo pipeline de DMA de OAM no NMI.
2. **Comparação com o jogo original e causa dos 180,5–212,4 ms.** No `bsnes-mercury`, o `diff > 50` ocorre nos quadros `131, 251, 371, 491` (**43,8–46,8 ms** após `vert == 337`; `Snes9x`: 45,8–48,5 ms) nos quatro saltos longos e no quadro `125` (**60,3 ms**; `Snes9x`: 61,5 ms) no salto curto. Os +16,64 ms extras do salto curto são autênticos do SNES original: no quadro `122` (`vert == 337`), DK ainda conclui a pose de queda `$016C`, e o hook `CODE_BEA755` zera o temporizador para disparar `CODE_BEA737` (SFX `$64`) e a pose `$0174` no quadro `123`. Já a diferença de **+49 ms** (+3 quadros) presente no `reference.pcm` anterior do port (quadros `134/254/374/494` e `128`) era um **defeito comprovado do acoplamento síncrono**: `Rev1Step` chama `RtlRunFrame` e `RtlRenderAudio` na mesma thread, mas `rtl_render_native()` em `upstream/snesrecomp/runner/src/common_rtl.c` mantinha `RTL_AUDIO_TARGET_NATIVES = 2136u` (feito para callbacks assíncronos), acumulando **1.672–1.673 pares nativos (+52,1 ms / 3,13 quadros)** no ring do S-DSP sem acrescentar proteção contra pausas do Windows. Os `95,7–103,5 ms` restantes no Windows decompõem-se em **66,56 ms** dos 4 blocos de reserva WinMM (`AUDIO_START_BLOCKS = 5`, mantidos para absorver pausas de até ~53 ms) mais **29,3–36,7 ms** da fila WinMM → Windows Audio Engine (2 ou 3 períodos WASAPI de 10 ms + fase de partida, explicando a variação de ~7,4 ms entre `tjump` e `tshort`, somados a 2,35 ms fixos do filtro SRC 32.040→48.000 Hz).

| Parcela da latência medida (`f_vert` → captura WASAPI) | Antes (`2136u`) | Depois (`560u`) | Origem |
| --- | ---: | ---: | --- |
| Fase da animação no salto curto (`vert == 337` → `f_anim`) | 0 / +16,6 ms | 0 / +16,6 ms | Jogo original (confirmado em `bsnes`/`Snes9x`) |
| 65816 → Timer 0 SPC700 + 2 ticks SFX `$64` (`diff > 50`) | 32,2–40,8 ms | 32,2–40,8 ms | Jogo original (`bsnes`: 43,8–46,8 ms) |
| Ring interno do S-DSP em `RtlRenderAudio` | **+52,1 ms** | **+1,4 ms** | Corrigido em [Rev1Audio.cmake](../cmake/Rev1Audio.cmake) |
| Reserva WinMM (`AUDIO_START_BLOCKS = 5`) | +66,6 ms | +66,6 ms | Proteção contra pausas no Windows (preservada) |
| WinMM → Windows Audio Engine + SRC (`32.040 → 48.000 Hz`) | +29,3–36,7 ms | +38,0–56,0 ms\* | Mixer compartilhado do Windows (varia por fase de partida) |

\*Na revalidação pós-correção, a rodada de `tshort` iniciou em fase WASAPI mais alta (`vs_PCM = 122,6 ms`, `total_lag = 180,6 ms`); em `tjump` (`vs_PCM = 104,5–105,5 ms`), `total_lag` caiu de `180,5–189,1 ms` para **`137,9–147,2 ms`**.

3. **Primeiro bônus de Jungle Hijinxs.** A auditoria quadro a quadro da captura anterior (`saltos/bonus/`, 845 quadros, entradas `22 → 6 → 8`) confirmou continuidade integral no Windows (`0` envios com fila vazia, `0` flags de descontinuidade nos 1.401 pacotes WASAPI, `0` amostras de desvio de alinhamento nas 247 janelas audíveis de 100 ms e 126 de 250 ms, `r >= 0,9996`). O ponto sinalizado anteriormente no quadro global `7.999` corresponde ao `DSP FLG.MUTE` nativo do SPC700 no silêncio de recarga de ~982 ms na volta `6 → 8` (confirmado em `bsnes-mercury` e `Snes9x` com `31.463` pares exatos), mas surgia atrasado em ~35–45 ms pelo mesmo ring de `2136u`.
4. **Correção aplicada e revalidação.** [Rev1Audio.cmake](../cmake/Rev1Audio.cmake) ajusta `RTL_AUDIO_TARGET_NATIVES` para `560u` na cópia de compilação de `common_rtl.c`, mantendo `upstream/` intacto, a cadência de 60,0988 Hz, `AUDIO_START_BLOCKS = 5` e as traduções aprovadas. Nos novos binários (`DKC-Rev1-PTBR-Piloto.exe` SHA-256 `7c96ee86…`, `dkc_rev1_headless.exe` PT-BR `16d513f3…`, `DKC-Rev1-Teste.exe` `12adb24a…`, `dkc_rev1_headless.exe` base `601cdedb…`):
   - **Saltos (`reference.pcm` vs `bsnes-mercury`):** os quatro saltos longos passaram de `84,3–92,8 ms` (`f = 134/254/374/494`) para **`33,6–42,1 ms`** (`f = 131/251/371/491`, mesmos quadros de `bsnes-mercury` e `Snes9x`), e o salto curto passou de `108,7 ms` (`f = 128`) para **`58,0 ms`** (`f = 125`, mesmo quadro de `bsnes-mercury`, `60,3 ms`), com redução exata de **~50,7 ms** no PCM gerado e `0` impulsos ou silêncios abruptos em `audit_pcm.py`. O impacto principal (`VOL = $50`, `> 2.000`) caiu de `133,7–141,2 ms` para **`83,0–90,4 ms`** nos longos (`bsnes`: `80,9–83,5 ms`) e de `159,2 ms` para **`108,5 ms`** no curto (`bsnes`: `97,9 ms`).
   - **Primeiro bônus (solo e sob carga concorrente):** as transições silenciosas passaram de `+79,7 ms` (`ent = 6`) e `+89,1 ms` (`ent = 8`) para **`+29,0 ms`** (`bsnes`: `+34,5 ms`) e **`+38,4 ms`** (`Snes9x`: `+45,3 ms`, `bsnes`: `+53,7 ms`). `audit_pcm.py` retornou **0 impulsos e 0 silêncios abruptos**. As capturas WASAPI solo e sob execução concorrente de `dkc_rev1_headless.exe` mantiveram PCM idêntico byte a byte, `0` `queue_empty`, `0` flags WASAPI, correlação global `0,999953 / 0,999948` e `0` desvios de alinhamento em 123/123 (solo) e 122/122 (sob carga) janelas de 250 ms (`r >= 0,999629`).
   - **Regressão completa:** passaram **89/89** testes Python (incluindo `tests/test_rev1_audio_ring.py`), **5/5** alvos CTest nas configurações base e PT-BR, abertura de 750 quadros (`0` impulsos, `r >= 0,99989`), `verify_rev1_saves.py` (salvamento e reabertura a frio idênticos em desktop/headless/disco), `verify_ptbr_menu_pilot.py` (`6/6`), `verify_ptbr_candy_ui.py` (`3/3`), `verify_ptbr_candy_pilot.py --character cranky-tips --all-messages` (`27/27`, com os 27 PNGs idênticos byte a byte à revisão aprovada `45ad98f`), `check_ptbr_catalog.py` (V15, 298 regiões), inspeção PE portátil e paridade bit a bit de imagem/WRAM/VRAM/SRAM (`underflows = 1` apenas no quadro 0 silencioso, `dropped = 0`).

O [teste posterior no equipamento de Ryan](#escuta-em-jungle-hijinxs) encerrou DKC-BUG-8. Evidências privadas desta investigação em `evidence/2026-12-17/dkc-bug-8-investigacao/`.

### Conferência da revisão 9a68573

Em 17/12/2026, a comparação da fonte gerada para base e PT-BR com o arquivo original confirmou uma única linha alterada, o alvo de 560 pares. Passaram os 89 testes Python e os cinco alvos CTest em cada configuração. Os 27 PNGs das dicas do Cranky coincidem com a galeria aprovada.

Repetimos sem janela os roteiros `jump.inputs` (5.370 quadros) e `bonus.inputs` (8.235 quadros) nos pilotos PT-BR anterior e atual, com perfis separados. A imagem final, WRAM, VRAM, SRAM e entrada final coincidiram em cada par. Apenas o resumo do áudio e o número de quadros com áudio ativo mudaram.

Recalculamos os tempos nas gravações existentes. A tabela usa o retorno estimado ao chão como origem. O início suave e o impacto principal são a primeira diferença acima de 50 e de 2.000 unidades, respectivamente, contra o controle sem aquele salto. Os valores na saída digital usam o fim da apresentação do quadro e os horários dos pacotes WASAPI.

| Salto | Início no Windows antes | Início no Windows depois | Impacto principal no Windows depois |
| --- | ---: | ---: | ---: |
| Quatro longos | 180,5–189,1 ms | 137,9–147,2 ms | 187,4–195,5 ms |
| Um curto | 212,4 ms | 180,6 ms | 231,1 ms |

O início no PCM adiantou cerca de 50,7 ms e caiu nos mesmos quadros das duas referências emuladas. O impacto principal ainda difere do bsnes em até um quadro nos cinco saltos. No bônus, as duas capturas percorreram 22 → 6 → 8, com o mesmo PCM de origem e sem sinalização de descontinuidade ou fila vazia. A correlação mínima por canal foi de 0,99994 ou superior.

A conferência usa as gravações já coletadas e não mede a latência física do monitor ou dos fones. Resultados locais em `evidence/2026-12-17/dkc-bug-8-investigacao/revisao-codex-2213/`.

### Escuta em Jungle Hijinxs

**DKC-BUG-8 resolvido em 17/12/2026.** Ryan confirmou que ouviu os saltos e a entrada e saída do primeiro bônus sem problemas. A aprovação vale para esses trechos no piloto PT-BR de `9a68573` (SHA-256 `7c96ee86bccddd0ecfc5544f9f6116af3d42fea7cd491da980429517a2e14820`).

O atalho `--jungle` iniciou a fase sem carregar os saves pessoais. O registro confirma 4.800 quadros de preparação, dispositivo de áudio ativo, 4.105 quadros interativos e saída normal às 22h33 de Brasília. A identificação dos trechos ouvidos vem do relato de Ryan. Registro local em `evidence/2026-12-17/dkc-bug-8-investigacao/escuta-223351/sessao.log`.

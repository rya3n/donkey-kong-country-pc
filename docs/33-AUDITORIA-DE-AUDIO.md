# Revisão de áudio da v0.1.0-beta.1

Revisão de 16/12/2026 sobre o [código da beta](https://github.com/rya3n/donkey-kong-country-pc/tree/8575cd2). O objetivo foi procurar estalos após a [correção na troca de notas](32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#estalos-na-troca-de-notas) e separar falhas na geração do som de atrasos na reprodução pelo Windows.

**Resultado parcial.** A campanha chegou aos créditos e voltou ao título. A saída do Windows ainda apresentou interrupções curtas na visita à Candy e no primeiro bônus de Jungle Hijinxs (DKC-BUG-8). O protótipo de diagnóstico ficou fora da beta. A escuta de V17 pela entrada normal continua pendente.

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

**Próxima verificação.** Reduzir a espera após quadros atrasados e medir a reserva durante a gravação, preservando a escrita segura, o backup e a cadência do jogo. Repetir os trechos com e sem carga, comparar o áudio capturado e conferir a reabertura antes de alterar o executável aprovado. A medição digital não inclui alto-falantes ou fones.

Passaram 81 testes Python e três testes nativos. Registros, cópias instrumentadas e capturas permaneceram privados em `evidence/2026-12-15/` e `evidence/2026-12-16/auditoria-beta/`.

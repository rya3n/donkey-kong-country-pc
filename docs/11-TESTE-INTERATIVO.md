# Teste interativo no Windows

Protótipo experimental USA Rev 1, preparado em 2026-11-04 para o primeiro teste do usuário. Os dados da ROM permanecem locais. Ainda usa recompilação e interpretação de apoio, sem validação da campanha ou persistência.

Atualização de 2026-11-05: a persistência da Candy foi implementada e validada no cenário de QA. Para jogar com progresso pessoal, usar Jogar DKC.cmd ou o launcher antigo, agora pelo menu normal. Ver [Salvamento de progresso](13-SAVES.md). As instruções abaixo preservam a preparação inicial sem saves e o modo de entrada direta continua disponível apenas como teste isolado.

Retorno do primeiro teste: o usuário aprovou a experiência inicial e relatou perda de fluidez após a chuva. A correção de cadência e os testes posteriores estão em [Verificação de fluidez](12-FLUIDEZ.md). O registro abaixo preserva os limites da preparação inicial.

## Abrir e jogar

Depois da compilação com `./scripts/build_rev1.ps1`, abrir `Jogar DKC.cmd` ou `Jogar DKC - Teste.cmd` na raiz do projeto. Ambos iniciam pelo menu normal com saves persistentes. O usuário confirmou o fim das piscadas após a composição fora da tela. Os novos modos de imagem estão em [Apresentação da janela](14-APRESENTACAO.md).

Para o diagnóstico sem saves pessoais, executar o aplicativo com `--jungle` ou usar `Testar caverna.cmd`. A preparação percorre a receita de 4.800 quadros desde boot limpo e entrega o controle na entrada da fase. Não usa um save state nem modifica a ROM.

Abrir DKC-Rev1-Teste.exe sem argumentos inicia pelo boot normal. O programa procura o arquivo Donkey Kong Country (USA) (Rev 1).sfc junto ao executável e nos dois diretórios acima, conferindo o hash exato. Se não o encontrar, oferece o seletor de arquivo. Manter o executável em build/usa-rev1 e a receita em recipes/usa-rev1 para usar --jungle.

| Tecla | Controle |
| --- | --- |
| Setas | Direcional |
| Z | B do SNES: pular |
| X | Y do SNES: correr, rolar, pegar barril e arremessar ao soltar |
| C | A do SNES: trocar personagem |
| V | X do SNES |
| Enter | Start: iniciar/pausar |
| Shift | Select, também troca personagem |
| A / S | L / R |
| F6 | Alternar preencher / proporção original 4:3 |
| F11 | Entrar ou sair da tela cheia no monitor atual |
| Esc | Fechar o teste |

Clicar na janela para dar foco ao teclado. O jogo pausa ao perder o foco ou ser minimizado e limpa as teclas mantidas. Por padrão, o framebuffer 256×224 preenche toda a área da janela, esticando a imagem conforme sua proporção. F6 restaura 4:3, com bordas quando necessário. Ao fechar normalmente pelo modo de jogo habitual, a escolha do F6 fica salva no perfil e volta na próxima abertura. F11 usa o monitor em que a janela estiver. Ao sair da tela cheia, o jogo restaura a posição e o tamanho anteriores. Cada sessão começa em janela.

## Abrir direto pelo executável

No projeto compilado, abra `build/usa-rev1/DKC-Rev1-Teste.exe` ou `build/ptbr-pilot/DKC-Rev1-PTBR-Piloto.exe` pelo Explorador. Os atalhos `.cmd` continuam disponíveis. A ROM verificada na raiz do projeto é encontrada automaticamente, e o progresso fica em `data/` na raiz.

Para usar uma pasta portátil, coloque o executável compilado e sua ROM local USA Rev 1 na mesma pasta gravável. Use o nome `Donkey Kong Country (USA) (Rev 1).sfc` no arquivo local da ROM. Depois, abra o `.exe` diretamente. Os dados ficam na pasta `data/` ao lado do executável, em `usa-rev1/saves/` para a versão base ou `usa-rev1-ptbr-pilot/saves/` para o piloto. Para levar o progresso junto com a pasta, feche o jogo antes de movê-la.

O host identifica a árvore de trabalho pelo diretório `build` e pela presença de `config/roms/usa-rev1.json` na raiz. Fora dessa estrutura, usa a pasta do executável para os dados. A busca usa os caminhos do executável, e o seletor de arquivo é a alternativa quando a ROM compatível não está nos locais automáticos. [Validação da abertura direta](05-VALIDACAO.md#abertura-direta-no-windows-v18)

### Preparar uma cópia portátil PT-BR

Após conferir a compilação local e seu SHA-256, execute na raiz do projeto o comando abaixo. O hash do exemplo identifica a beta 2 de 18/12/2026. Para outra compilação, use o hash validado para ela.

```powershell
python scripts/package_ptbr.py --expected-exe 1de13a168d9dcb6c622b8403894d22fc40bcbb5c19c270dfca1c72b8a96590a5
```

O script valida o executável e a ROM local antes de criar `artifacts/Windows-PT-BR-1de13a16/`. Ele recusa uma pasta de destino existente para preservar os dados de quem já jogou.

- **Neste PC** — Abra `Jogar/Donkey Kong Country.exe`. A pasta contém a ROM privada e começa com um perfil novo. O progresso da pasta de desenvolvimento permanece separado.
- **Teste em outro PC** — Extraia o ZIP de teste em uma pasta gravável. Siga o `LEIA-ME.txt` e coloque sua própria ROM com o nome indicado ao lado do executável. Mantenha a pasta `data` ao mover o jogo.

A pasta privada `Jogar` fica no computador local. A [beta 2](https://github.com/rya3n/donkey-kong-country-pc/releases/tag/v0.1.0-beta.2) tem um [ZIP verificado](https://github.com/rya3n/donkey-kong-country-pc/releases/download/v0.1.0-beta.2/DKC-PT-BR-Windows-x64.zip) com executável, guia e licenças. [Verificações da beta 2](05-VALIDACAO.md#beta-2-para-windows)

## DualShock 4

O jogador 1 pode usar o DualShock 4 sem programa auxiliar. Com a janela em foco, solte os comandos após conectar ou religar. Use o direcional ou analógico esquerdo para andar, ✕ para pular, □ para correr ou rolar, ○ para trocar e Options para pausar. Se houver um controle XInput conectado, ele tem prioridade.

O Windows entrega os comandos via Raw Input. O programa reconhece os modelos Sony 054C:05C4 e 054C:09CC. Ao perder foco ou receber aviso de remoção, limpa os comandos. Uma pausa superior a 500 ms nos relatórios também libera os comandos. O ensaio físico foi por Bluetooth com o modelo 09CC.

## Controle XInput

O host Windows reconhece um controle XInput para o primeiro jogador ao abrir o jogo ou ao conectá-lo com o aplicativo em foco. O teclado continua disponível. A leitura usa a biblioteca XInput 9.1.0 do Windows. [Versões do XInput](https://learn.microsoft.com/en-us/windows/win32/xinput/xinput-versions)

| Controle Xbox | Ação no jogo |
| --- | --- |
| Direcional ou analógico esquerdo | Direcional do SNES |
| A | B do SNES, pular |
| X | Y do SNES, correr, rolar, pegar barril e arremessar ao soltar |
| B | A do SNES, trocar personagem |
| Y | X do SNES |
| Menu / Start | Start, iniciar ou pausar |
| View / Back | Select, também troca personagem |
| LB / RB | L / R do SNES |

Se o controle desconectar, o jogo libera seus comandos no próximo quadro e volta a procurar por um controle a cada segundo enquanto estiver em foco. Ao conectar ou voltar à janela, solte os botões e centralize o analógico antes de jogar. Isso evita enviar ao jogo um botão que já estava pressionado.

Para repetir o teste da V12, use `Testar caverna.cmd` com um controle físico. Mova com o direcional e o analógico, pule com A, corra com X e pause com Menu. Desconecte enquanto estiver movendo, solte os comandos e reconecte. O personagem deve parar de receber comandos do controle na desconexão e voltar a responder após a reconexão. Registre também se a perda de foco e a retomada exigem soltar os comandos mantidos. [Situação da V12](05-VALIDACAO.md#controle-xinput-v12)

## Implementação e resultado

Host Windows próprio em runner/desktop_win32.c, com GDI para apresentação e WinMM para áudio PCM estéreo de 32.040 Hz. Não houve instalação de nova biblioteca. A rotina de execução e produção de áudio é compartilhada com o runner automatizado por runner/usa_rev1.h.

Compilados os dois alvos com MSVC. Após compartilhar a rotina, os testes de 600 quadros e da receita de 4.800 quadros repetiram todos os campos dos relatórios anteriores: imagem, WRAM, VRAM, cadeia de áudio e contagens. Isso verifica a regressão do núcleo; não comprova a apresentação ou qualidade sonora na janela.

O processo interativo foi iniciado com --jungle e expôs a janela de controle após a preparação, respondendo ao Windows. A captura via Computer Use falhou duas vezes, com FrameArrived timed out e window capture timed out. Não foram enviados comandos de jogo após essas falhas. A inspeção visual, o áudio audível e as ações ao vivo ficam para o teste do usuário.

## Limites

O host atual oferece saves da Candy e tela cheia, adicionados após o primeiro teste descrito acima. O ensaio com controle físico continua pendente. Save states ficam fora do escopo do salvamento com a Candy. A escuta no dispositivo segue pendente na V09. Se o dispositivo de áudio não abrir, o programa avisa e permite continuar sem som. Falhas de execução encerram o trecho com mensagem, sem ignorar watchdog ou erros da engine.

O log DKC-Rev1-teste.log fica junto ao executável e é refeito a cada abertura. Fechar o jogo antes de consultá-lo; a abertura atual do log pode bloquear leitura simultânea. Evidências locais da compilação e regressão estão em evidence/2026-11-04/usa-rev1/. A divergência da candidata de 55 variantes continua aberta; esta versão mantém a configuração padrão de 39.

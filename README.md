<p align="center">
  <img src="docs/assets/readme/capa-snes.svg" width="960" alt="Donkey Kong Country — Port para PC. Capa retrô com cartucho de Super Nintendo, barril DK e selva em tons de verde.">
</p>

<p align="center">
  <img src="docs/assets/readme/traduzido-pt-br.gif" width="800" alt="Donkey Kong Country traduzido para PT-BR, em animação pixel art.">
</p>

# Donkey Kong Country — Port para PC

<p align="center">
  <strong>Port nativo para Windows</strong> · <strong>Traduzido para PT-BR</strong> · <strong>USA v1.1 (Rev 1)</strong>
</p>

<p align="center">
  <a href="#como-jogar"><img src="docs/assets/readme/start.svg" width="290" alt="START — Como jogar"></a>
  &nbsp;
  <a href="https://buymeacoffee.com/ryan476328l"><img src="docs/assets/readme/buy-me-a-coffee.svg" width="290" alt="Buy Me a Coffee — Apoie o port"></a>
</p>

<p align="center">
  <a href="docs/04-AMBIENTE-E-REPRODUCAO.md"><strong>Configurar e compilar</strong></a> ·
  <a href="#mapa-da-campanha"><strong>Mapa da campanha</strong></a> ·
  <a href="#traducao-pt-br"><strong>Tradução PT-BR</strong></a> ·
  <a href="CHANGELOG.md"><strong>Atualizações</strong></a>
</p>

---

**Projeto concluído em 19/12/2026.** A campanha principal foi validada até os créditos e o retorno ao título. A tradução em português do Brasil, o áudio e o salvamento foram aprovados. O teste em outro computador e os testes com controles de PS4 e Xbox encerraram a validação. [Registro do aceite](docs/05-VALIDACAO.md#aceite-final).

Este port para Windows foi desenvolvido a partir do trabalho público do DKC1Recomp.

**[Baixar para Windows x64 · ZIP com executável, guia e licenças](https://github.com/rya3n/donkey-kong-country-pc/releases/download/v0.1.0-beta.2/DKC-PT-BR-Windows-x64.zip)** · [Notas da v0.1.0-beta.2](https://github.com/rya3n/donkey-kong-country-pc/releases/tag/v0.1.0-beta.2)

A beta em PT-BR exige uma cópia própria da ROM USA Rev 1. O executável é portátil e inclui suporte a teclado, XInput e DualShock 4.

<a name="como-jogar"></a>

## 🎮 Como jogar

1. Baixe e extraia o ZIP em uma pasta onde você possa gravar arquivos.
2. Coloque sua ROM **USA v1.1 (Rev 1)** sem cabeçalho nessa pasta com o nome `Donkey Kong Country (USA) (Rev 1).sfc`. Se preferir outro nome, escolha o arquivo quando o jogo abrir.
3. Dê dois cliques no executável. Ao atualizar, mantenha a pasta `data` junto dele para preservar seu progresso.

No DualShock 4, use o direcional ou analógico esquerdo para mover, ✕ para pular, □ para correr, ○ para trocar e Options para pausar. Solte os comandos ao reconectar. Um controle XInput conectado tem prioridade.

<details>
<summary>Compilar a partir do código-fonte</summary>

Use Windows x64, Git, Python 3.11 ou superior e Visual Studio 2022 ou Build Tools com MSVC x64, SDK do Windows, CMake e Ninja.

1. Extraia o código em uma pasta gravável. Coloque sua cópia da **USA v1.1 (Rev 1)** sem cabeçalho adicional na raiz do projeto, com o nome `Donkey Kong Country (USA) (Rev 1).sfc`. Confira a [identificação da ROM](docs/10-USA-REV1-BRINGUP.md#entrada-e-procedência).
2. Abra o PowerShell nessa pasta. Execute uma linha por vez e resolva eventuais erros antes de avançar. O primeiro comando baixa a base do projeto e só é necessário se a pasta `upstream` ainda não existir.

```powershell
git clone --branch v0.0.17 --recurse-submodules https://github.com/elliotttate/DKC1Recomp.git upstream
python scripts/check_project.py
python scripts/generate_rev1.py --rom '.\Donkey Kong Country (USA) (Rev 1).sfc'
.\scripts\build_ptbr_pilot.ps1
```

3. Abra **[Testar DKC - PT-BR.cmd](Testar%20DKC%20-%20PT-BR.cmd)**. Escolha um arquivo no menu e salve na Candy. Para continuar, reabra pelo mesmo atalho e selecione o mesmo arquivo.

Para compilar a versão base, siga o [roteiro da Rev 1](docs/10-USA-REV1-BRINGUP.md#reprodução-atual) e abra [Jogar DKC.cmd](Jogar%20DKC.cmd).

</details>

| Comando | Teclas |
| :--- | :--- |
| Mover | <kbd>↑</kbd> <kbd>↓</kbd> <kbd>←</kbd> <kbd>→</kbd> |
| Pular · Correr ou rolar · Trocar personagem | <kbd>Z</kbd> · <kbd>X</kbd> · <kbd>C</kbd> |
| Start · Fechar | <kbd>Enter</kbd> · <kbd>Esc</kbd> |
| Preencher ou 4:3 · Janela ou tela cheia | <kbd>F6</kbd> · <kbd>F11</kbd> |

O modo preencher mantém toda a imagem, esticando-a conforme o formato da janela ou monitor. Detalhes em [Teste interativo](docs/11-TESTE-INTERATIVO.md).

> [!TIP]
> A beta em português salva em `data/usa-rev1-ptbr-pilot/saves/`. A versão base usa `data/usa-rev1/saves/`. Veja o [guia de salvamento](docs/13-SAVES.md).

<p align="center">
  <a href="docs/13-SAVES.md"><img src="docs/assets/readme/cabana-de-salvamento.webp" width="720" alt="Abrir o guia de salvamento. Uma cabana iluminada na selva em pixel art."></a>
</p>

<a name="mapa-da-campanha"></a>

## 🗺️ Mapa da campanha

<p align="center">
  <img src="docs/assets/readme/mapa-dos-mundos.webp" width="960" alt="Mapa em pixel art. Uma trilha dourada passa pela selva, pelas minas, pelo vale das pontes suspensas e pela geleira.">
</p>

| Mundo | Até onde foi o teste |
| :--- | :--- |
| 🌴 [**Kongo Jungle**](docs/21-DICAS-KONGO-JUNGLE-PT-BR.md) | Rota principal validada, com save na Candy e vitória sobre Very Gnawty. |
| ⛏️ [**Monkey Mines**](docs/22-DICAS-MONKEY-MINES-PT-BR.md) | Percurso contínuo finalizado. |
| 🌿 [**Vine Valley**](docs/23-DICAS-VINE-VALLEY-PT-BR.md) | Percurso contínuo finalizado, com vitória sobre Queen B. |
| ❄️ [**Gorilla Glacier**](docs/24-DICAS-GORILLA-GLACIER-PT-BR.md) | Rota principal concluída, com vitória sobre *Really Gnawty*. |
| 🏭 [**Kremkroc Industries Inc.**](docs/25-DICAS-KREMKROC-INDUSTRIES-PT-BR.md) | Rota principal concluída, com vitória sobre *Boss Dumb Drum*. |
| 🪨 [**Chimp Caverns**](docs/26-DICAS-CHIMP-CAVERNS-PT-BR.md) | Rota principal concluída, com vitória sobre *Necky's Revenge*. |
| **Gang-Plank Galleon** | King K. Rool derrotado. Encerramento, créditos e retorno à tela de título confirmados. |

A **rota principal da campanha** foi validada até o retorno à tela de título no piloto sem janela. Após a vitória em *Gang-Plank Galleon*, o jogo gravou o slot 1 automaticamente. Ao reabrir, o slot mostrou **00:54 e 34%**, e a partida carregou com *Jungle Hijinxs* selecionada. [Campanha, persistência e roteiro](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#gang-plank-galleon-e-final-da-campanha).

<a name="traducao-pt-br"></a>

## 🍌 Tradução PT-BR

A tradução reúne **217 diálogos**. São **8 da Candy**, **13 do Funky** e **196 do Cranky**, incluindo **27 dicas** de fases. Os **32 registros dos créditos** tiveram os rótulos traduzidos e as atribuições conferidas no jogo. A apresentação do elenco ganhou sete títulos e quatro falas em PT-BR, com os 36 nomes preservados. A sinalização gráfica prevista está localizada e verificada em capturas (**APRESENTA** na abertura, **FIM DE JOGO**, placa **SAÍDA**, tonel **PARE**/**SIGA**, placas **GRUTAS** e placas da mina em Chimp Caverns: **MINA**, **SAÍDA** e **...RADA**). [Cobertura da tradução](docs/15-PT-BR.md#cobertura-consolidada-e-pendências)

[Preparação e glossário](docs/15-PT-BR.md) · [Piloto dos menus](docs/16-PILOTO-PT-BR.md) · [Inventário dos diálogos](docs/30-DIALOGOS-CRANKY-PT-BR.md)

---

## 📖 Guias e documentação

| Para | Abra |
| :--- | :--- |
| Entender o port e a recompilação | [Visão e escopo](docs/01-VISAO-E-ESCOPO.md) · [Arquitetura](docs/03-ARQUITETURA.md) |
| Reproduzir a configuração e os testes | [Ambiente e reprodução](docs/04-AMBIENTE-E-REPRODUCAO.md) · [Plano de validação](docs/05-VALIDACAO.md) |
| Consultar as mudanças | [Changelog](CHANGELOG.md) · [Etapas e pendências](docs/06-ETAPAS-E-PENDENCIAS.md) |

<details>
<summary>Índice completo dos documentos</summary>

| Documento | O que você encontra |
| --- | --- |
| [Visão e escopo](docs/01-VISAO-E-ESCOPO.md) | Objetivo, requisitos e limites da primeira versão |
| [Diagnóstico e evidências](docs/02-DIAGNOSTICO.md) | Arquivos, hashes, ferramentas e verificações realizadas |
| [Arquitetura](docs/03-ARQUITETURA.md) | Caminho da ROM até o executável e papel de cada componente |
| [Ambiente e reprodução](docs/04-AMBIENTE-E-REPRODUCAO.md) | Pré-requisitos e roteiro proposto de compilação |
| [Plano de validação](docs/05-VALIDACAO.md) | Como comprovar que o port funciona |
| [Etapas e pendências](docs/06-ETAPAS-E-PENDENCIAS.md) | Sequência do trabalho, dependências e critérios de conclusão |
| [Registro de decisões](docs/07-DECISOES.md) | O que foi decidido e o que permanece como proposta |
| [Créditos e publicação](docs/08-CREDITOS-E-PUBLICACAO.md) | Procedência do código e organização do futuro repositório |
| [Ferramentas e referências](docs/09-FERRAMENTAS-E-REFERENCIAS.md) | Repositórios sugeridos e possível uso no projeto |
| [Protótipo USA Rev 1](docs/10-USA-REV1-BRINGUP.md) | Comandos atuais, resultados e limites do primeiro executável |
| [Teste interativo](docs/11-TESTE-INTERATIVO.md) | Como abrir a janela e testar com teclado |
| [Verificação de fluidez](docs/12-FLUIDEZ.md) | Correção de cadência, comparação e matriz de entradas |
| [Salvamento de progresso](docs/13-SAVES.md) | Saves da Candy, backup e testes entre processos |
| [Apresentação da janela](docs/14-APRESENTACAO.md) | Correção de piscadas confirmada, preencher/4:3 e tela cheia adaptável |
| [Preparação PT-BR](docs/15-PT-BR.md) | Glossário, preservação dos nomes, inventário parcial e rascunhos |
| [Piloto PT-BR dos menus](docs/16-PILOTO-PT-BR.md) | Build separado, cinco rótulos gráficos, acentos e regressão |
| [Primeiras falas da Candy](docs/17-CANDY-PT-BR.md) | Apresentação, instruções de salvamento, fonte de diálogo e prévia isolada |
| [Oito falas da Candy](docs/18-CANDY-FALAS-COMPLETAS.md) | Mensagens de revisita, Honey Kong preservado e galeria de revisão |
| [Falas do Funky Kong](docs/19-FUNKY-PT-BR.md) | Quatro mensagens, Jumbo Barrel, restrição de transporte e prévias |
| [Primeiro lote do Cranky e fonte](docs/20-CRANKY-E-FONTE-PT-BR.md) | Seis saudações e correção da altura do ê na fonte compartilhada |
| [Dicas de Kongo Jungle](docs/21-DICAS-KONGO-JUNGLE-PT-BR.md) | Cinco dicas de fases, nomes preservados e revisão das pistas |
| [Dicas de Monkey Mines](docs/22-DICAS-MONKEY-MINES-PT-BR.md) | Quatro dicas adicionais, pneus, bananas e salto antecipado |
| [Dicas de Vine Valley](docs/23-DICAS-VINE-VALLEY-PT-BR.md) | Identificação do grupo na Rev 1 e três dicas de Vine Valley |
| [Dicas de Gorilla Glacier](docs/24-DICAS-GORILLA-GLACIER-PT-BR.md) | Cinco dicas de Gorilla Glacier, nomes completos e pistas preservados |
| [Dicas de Kremkroc Industries Inc.](docs/25-DICAS-KREMKROC-INDUSTRIES-PT-BR.md) | Cinco dicas de Kremkroc Industries Inc., nomes completos, Gnawty e pistas preservados |
| [Dicas de Chimp Caverns](docs/26-DICAS-CHIMP-CAVERNS-PT-BR.md) | Cinco dicas de Chimp Caverns, fechando as 27 dicas dos seis mundos |
| [Retorno rápido do Cranky](docs/27-RETORNO-RAPIDO-CRANKY-PT-BR.md) | Onze mensagens de retorno rápido do Cranky em PT-BR |
| [Treze falas do Funky Kong](docs/28-FUNKY-FALAS-COMPLETAS.md) | Nove falas de revisita do Funky, fechando as 13 mensagens do personagem |
| [Saudações do Cranky](docs/29-SAUDACOES-COMPLETAS-CRANKY-PT-BR.md) | As 41 saudações e o piloto de 100 diálogos |
| [Inventário de diálogos do Cranky](docs/30-DIALOGOS-CRANKY-PT-BR.md) | As 117 falas finais do lote e as duas correções de texto |
| [Primeira sessão de campanha PT-BR](docs/31-INICIO-CAMPANHA-PT-BR.md) | Rota de teste desde o menu, com visita ao Cranky e entrada em Reptile Rumble |
| [Áudio e progresso na campanha PT-BR](docs/32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md) | Roteiro contínuo até o salvamento da Candy em Gorilla Glacier e reabertura do slot com 21% |
| [Log de atualizações](CHANGELOG.md) | Histórico datado do que mudou e do que foi verificado |

</details>

<details>
<summary>Notas técnicas e organização dos arquivos</summary>

Após compilar, abra **Jogar DKC.cmd**, escolha seu arquivo no menu e salve na Candy. Para continuar, reabra e selecione o mesmo arquivo. Saves em data/usa-rev1/saves/, fora da pasta de build; detalhes em [Salvamento de progresso](docs/13-SAVES.md). O launcher antigo Jogar DKC - Teste.cmd também abre pelo menu normal. Testar caverna.cmd é isolado dos saves pessoais.

Após o primeiro teste do usuário, corrigimos a cadência da janela preservando 60,0988 Hz e verificamos trechos iniciais de 40 entradas de fases e chefes. Resultados e cobertura em [Verificação de fluidez](docs/12-FLUIDEZ.md).

## Situação em uma leitura

- A decisão atual é trabalhar com a ROM USA Rev 1 disponível (v1.1), substituindo a espera pela v1.0. A v1.2 também está na pasta e é rejeitada pelo novo perfil.
- A configuração Rev 1 começa pelos vetores da própria ROM, sem importar os endereços e adaptações de gameplay da v1.0.
- A base de desenvolvimento está fixada na v0.0.17, commit `559bab62596a97e91f389b39cdeb6cda981ab7c9`, com engine e submódulos identificados em `config/upstream.lock.json`.
- MSVC, CMake e Ninja foram instalados e verificados em E:\Ferramentas. O SDK do Windows e o instalador compartilhado da Microsoft permanecem no C:.
- O usuário confirmou a fluidez e os saves da Candy passaram por três reinícios em processos novos. A rota principal foi concluída. Save states e ampliação experimental da recompilação ficam fora da entrega.

## Organização dos arquivos

```text
README.md                  entrada da documentação
CHANGELOG.md               log de atualizações
docs/                      documentos do nosso projeto
config/roms/               identidade da entrada experimental
recomp/usa-rev1/            configuração nova de recompilação
runner/                    integração própria com o runtime
recipes/usa-rev1/           sequência reproduzível de botões
experimental/              fontes derivadas privadas; ignoradas
build/                     executáveis locais; ignorados
data/usa-rev1/saves/        progresso pessoal e backup; ignorados
upstream/                  clone independente do DKC1Recomp
downloads/                 arquivo ZIP oficial baixado
runtime/                   pacote oficial extraído, sem validação de gameplay local
*.smc / *.sfc              arquivos locais do usuário; fora da publicação
```

Os documentos em Markdown são a referência técnica versionável. A área exclusiva do projeto no Notion funciona como índice e cópia de consulta desta edição; a atualização entre os dois lugares é manual e deve ser registrada no log. Este projeto não tem relação de sincronização automática com o repositório dos autores do DKC1Recomp.

Os links de navegação do Notion privado ficam no arquivo local `.project-local.md`, excluído da publicação. O conteúdo técnico público pode ser consultado pelos documentos deste repositório.

**Próximas tarefas:** ampliar o teste de campanha e de saves com progresso real e investigar a divergência de memória/áudio encontrada ao ampliar a recompilação. O roteiro atual de persistência está em [Salvamento de progresso](docs/13-SAVES.md). A suíte pública anterior executou 303 testes, com 2 erros e 10 ignorados; esse resultado permanece registrado, sem declaração de aprovação.

Para repetir a checagem local, execute `python scripts/check_project.py` ou use `--json` para obter um relatório estruturado. O verificador retorna código 1 quando há pré-requisitos pendentes e não altera a ROM, o código ou o sistema.

</details>

## ☕ Apoie o projeto

Se este port te ajudou a reviver um clássico no PC e você quiser apoiar novos ports de jogos antigos e atualizações, pode pagar um café:

<p align="left">
  <a href="https://buymeacoffee.com/ryan476328l"><img src="docs/assets/readme/buy-me-a-coffee.svg" width="290" alt="Buy Me a Coffee — Apoie o port"></a>
</p>

## Créditos e publicação

Este é um projeto de fã baseado no trabalho público do [DKC1Recomp](https://github.com/elliotttate/DKC1Recomp). Donkey Kong Country é o jogo original da Rare para Super Nintendo, publicado pela Nintendo.

Publicamos documentação, configuração e integração próprias; os arquivos de jogo, fontes derivadas da ROM e binários permanecem locais.

[Créditos, procedência e escopo da publicação](docs/08-CREDITOS-E-PUBLICACAO.md)

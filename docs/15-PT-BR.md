# Preparação da tradução PT-BR

**Tradução concluída e aceita.** A revisão cobriu os menus, as falas, as dicas, a sinalização, o elenco e os créditos previstos. Os nomes preservados fazem parte da localização. [Encerramento da entrega](05-VALIDACAO.md#aceite-final).

O piloto da USA Rev 1 reúne 217 diálogos em português brasileiro, seis rótulos de menu, 11 textos da apresentação do elenco e os rótulos dos 32 registros de créditos. Em 2026-11-28, a auditoria conferiu o catálogo no executável e registrou as lacunas de texto gráfico. [Cobertura atual e pendências](#cobertura-consolidada-e-pendências).

## Regra editorial

- Manter nomes próprios de personagens, inimigos, animais, lugares, fases, marcas e pessoas dos créditos. Preservar grafia, identidade e pontuação; não substituir por uma tradução literal.
- Preservar os nomes completos do mapa, incluindo os locais de serviço. O termo genérico “ponto de salvamento” pode aparecer numa instrução sem renomear Candy's Save Point.
- Traduzir menus, mensagens, instruções e falas com português brasileiro natural, mantendo a informação de gameplay e a personalidade de quem fala.
- Manter apelidos e termos ambíguos enquanto o contexto não estiver revisto. Não expandir uma abreviação, inventar parentesco ou trocar uma referência para facilitar o encaixe.
- Rever mensagens consecutivas em conjunto. Uma frase pode continuar no próximo registro; revisar uma entrada isolada pode mudar o sentido.
- Usar acentos corretos nos rascunhos. A fonte e o espaço disponível precisam ser verificados antes de integrar a tradução; remover acentos não é a solução padrão.

Exemplos protegidos: Donkey Kong, Diddy Kong, Cranky Kong, Candy Kong, Funky Kong, K. Rool, Rambi, Enguarde, Expresso, Winky, Squawks, Kremlings, DK, KONG e TNT. Nomes como Jungle Hijinxs permanecem originais. A política inicial está em localization/pt-BR/policy.json; os rótulos completos do mapa também são protegidos pelo verificador do catálogo.

Termos genéricos iniciais: save → salvar; lives → vidas; level → fase; bonus room → sala de bônus; jump → pular. Essa lista nunca se sobrepõe a um nome próprio completo.

## Inventário inicial da Rev 1

O leitor próprio confere tamanho e SHA-256 exatos antes de ler a ROM. Os limites abaixo foram conferidos nos dados da Rev 1. A referência de disassembly é da v1.0: não foram importados seus offsets como se fossem equivalentes. Por exemplo, o bloco de créditos da nossa entrada começa em 0x01EFFC, enquanto a referência identifica o início em 0x01EFDE.

| Região | Intervalo de arquivo, fim exclusivo | Registros | Conteúdo observado |
| --- | --- | --- | --- |
| map_names_en | 0x38A50B–0x38A7EA | 50 | Rótulos em inglês do mapa, incluindo o marcador ERROR; preservar nesta etapa |
| cast_en | 0x01DFD5–0x01E1BC | 47 | Nomes, títulos e falas curtas da apresentação do elenco |
| credits_en | 0x01EFFC–0x01F405 | 32 | Créditos, nomes e brincadeiras do encerramento |
| dialogue_en | 0x3C03C8–0x3C35CA | 217 | Bloco de falas em inglês |
| **Total inicial** | **Quatro regiões** | **346** | **Cobertura parcial do texto do jogo** |

Nessas regiões, o bit alto marca o último caractere de uma linha; parte dos blocos separa mensagens com zero. O leitor mantém linhas, offsets e comprimentos originais. Um caractere/controle desconhecido ou um limite incompleto interrompe a leitura; não é descartado silenciosamente.

O inventário inicial abrange quatro blocos de texto. Menus, instruções desenhadas em gráficos e demais regiões são conferidos à parte.

## Resultados da extração inicial

- Extraído catálogo privado de 346 registros, com identidade da ROM e campos de revisão.
- Criados 12 rascunhos editoriais: duas saudações de Cranky, quatro falas de Funky e seis falas de Candy. São propostas de texto, ainda sem revisão em tela, quebras de linha ou codificação de acentos aprovadas.
- Os 50 rótulos do mapa ficaram preservados; 284 registros permanecem sem tradução e 12 estão em rascunho.
- Verificador passou no catálogo real: IDs, fonte, offsets e nomes protegidos preservados. Os seis testes com textos sintéticos passaram, incluindo rejeição de nome alterado, fonte modificada e aprovação indevida do rascunho.
- Hashes da ROM e do executável permaneceram iguais. O leitor não escreve na ROM; nenhum save foi aberto e nenhuma dependência foi instalada.

O verificador estrutural não julga fidelidade semântica, humor ou naturalidade. Cada fala exige revisão no contexto, e nomes novos devem ser incorporados ao glossário conforme forem identificados.

## Reprodução local

```powershell
python scripts/inventory_rev1_text.py --rom 'Donkey Kong Country (USA) (Rev 1).sfc' --out experimental/usa-rev1/pt-BR/catalog-initial.json
python scripts/check_ptbr_catalog.py --rom 'Donkey Kong Country (USA) (Rev 1).sfc' --original experimental/usa-rev1/pt-BR/catalog-initial.json --draft experimental/usa-rev1/pt-BR/catalog-draft-01.json
python -m unittest discover -s tests -p test_ptbr_review.py -v
```

O inventário recusa sobrescrever um arquivo existente. Para nova extração, escolher outro nome dentro de experimental/ ou evidence/, sem substituir o catálogo já editado. A ferramenta de inventário cria a fonte inicial; os rascunhos são trabalho editorial separado. Catálogos com textos originais e traduções ficam somente nas pastas privadas ignoradas; o repositório publica leitor, verificações, política e relatório.

Evidências desta execução: evidence/2026-11-05/pt-BR/. Catálogos locais: experimental/usa-rev1/pt-BR/. Não há patch de tradução ou alteração no runtime nesta entrega.

## Etapa prevista após a extração inicial

Localizar menus e suas tabelas/fontes na Rev 1, verificar os glifos de PT-BR e o espaço por linha, e definir como integrar dados traduzidos sem alterar endereços de código ou a identidade da ROM original. Depois, realizar um piloto visual separado, comparar execução, áudio e saves, e revisar as falas em tela. A cobertura de campanha continua registrada no plano de validação; a preparação editorial não a aprova automaticamente.

Referência estrutural consultada localmente: [disassembly de Yoshifanatic1, revisão c2080f4](https://github.com/Yoshifanatic1/Donkey-Kong-Country-1-Disassembly/tree/c2080f40469c716923f550706509a0d354229841). A referência declara suporte a USA v1.0 e licença GPLv3; nenhum trecho de sua implementação foi copiado para o leitor próprio. A extração desta etapa usa exclusivamente a ROM Rev 1 conferida.

## Revisão em jogo dos créditos

Em 2026-11-22, a revisão no piloto Windows PT-BR confirmou que os 32 registros do inventário `credits_en` cobrem os dois blocos exibidos no jogo. O leitor de inventário mantém os IDs atuais. Os intervalos abaixo usam offsets do arquivo USA v1.1 (Rev 1), com fim exclusivo.

| Trecho | Intervalo | Registros | O que revisar |
| --- | --- | ---: | --- |
| Créditos falsos no navio | `0x01EFFC–0x01F08F` | 7 | Título, cinco atribuições e a pergunta final. Preservar o efeito da grafia proposital com K, os nomes, o alinhamento pontilhado e o ponto de interrogação |
| Créditos reais após o elenco | `0x01F08F–0x01F405` | 25 | Cabeçalho e 24 grupos de crédito. Localizar títulos e funções e preservar grafia, ordem e associação de nomes e marcas |
| Apresentação do elenco | `0x01DFD5–0x01E1BC` | 47 | Conferir títulos e frases em revisão própria. Preservar nomes de personagens |

O inventário registra linhas de até 24 caracteres no trecho falso e até 28 no real. Use essas medidas para priorizar os casos de encaixe. A aprovação em PT-BR exige verificar a largura e o alinhamento na rolagem, os glifos das funções localizadas e a associação de cada nome ao seu grupo. Termos editoriais como “Programação”, “Testes” e “Agradecimentos” servem de referência para os rótulos de função.

Em dois perfis de QA, a revisão conferiu 17 capturas da sequência falsa e 41 da real. No navio, o quadro 229.272 mostra a pergunta final, e o quadro 229.811 marca o retorno do controle. No encerramento real, o quadro 245.894 mostra a abertura dos créditos, o quadro 250.889 mostra a última atribuição e o quadro 251.294 já mostra a sequência de abertura do jogo. As funções amostradas continuam em inglês. O manifesto do piloto contém 226 regiões de patch e nenhuma se sobrepõe aos intervalos de créditos ou de elenco. Os 59 testes Python passaram.

Os dois blocos podem ser alcançados pelo [roteiro do final da campanha](../recipes/usa-rev1/campaign-to-ending-title.inputs). As capturas de revisão ficam em `credits-review-fake/` e `credits-review-real/`, dentro de `evidence/2026-11-10/pt-BR/campaign-start/`. A tradução em jogo, a revisão dos glifos localizados e a escuta em janela permanecem pendentes.

### Prévia da rolagem com texto próprio

O [gerador de prévia](../scripts/preview_credit_text.py) lê um arquivo JSON UTF-8 com uma lista de linhas e cria um HTML local. Ele preserva as linhas em branco, normaliza acentos para NFC e destaca os trechos que excedem a largura de referência. A prévia tem pausa e controle de posição.

```powershell
python scripts/preview_credit_text.py --input evidence/texto-proprio.json --columns 24 --out evidence/previa-24.html
python scripts/preview_credit_text.py --input evidence/texto-proprio.json --columns 28 --out evidence/previa-28.html
```

Em 2026-11-22, o teste com 11 linhas sintéticas confirmou duas linhas acima da referência de 24 caracteres e uma acima da referência de 28. No Edge, a rolagem, a pausa, o controle de posição e os acentos passaram em larguras de 390 e 1.100 pixels. Os 59 testes Python passaram. Os resultados se referem à fonte do navegador. A fonte do jogo e a integração de um catálogo próprio ficam na etapa V15–V16.

### Créditos do navio em PT-BR

Em 2026-11-26, o piloto passou a exibir **Kréditos**, cinco funções em português com a grafia de brincadeira e a pergunta **O fim?**. O catálogo define os novos rótulos. O gerador lê os nomes na ROM local e ajusta os pontos de cada linha para manter os nomes na coluna original. A sequência reaproveita os glifos acentuados dos diálogos. A legenda mais longa da abertura usa um byte recuperado na pergunta final. O bloco continua com 146 bytes e com os mesmos ponteiros de início e fim.

Dois processos com perfis isolados retomaram o mesmo estado de QA antes do sétimo golpe, no quadro 228.020, e executaram até o quadro 254.444 do [roteiro de encerramento](../recipes/usa-rev1/campaign-to-ending-title.inputs). Em 29 pontos comparados, os 15 quadros com diferença visual ficaram na rolagem dos créditos falsos. A inspeção confirmou os sete registros em português e a posição dos nomes nas cinco atribuições.

King K. Rool retomou a luta no quadro 229.811, e o roteiro confirmou os três golpes restantes e o retorno ao título. O buffer de sprites ainda continha 22 bytes diferentes no quadro de retomada. A imagem coincidiu a partir desse ponto, e toda a WRAM voltou a coincidir nos pontos amostrados a partir de 250.844. O save final de 2.048 bytes foi idêntico nos dois perfis. Os 66 testes Python e os três alvos do CTest de cada compilação passaram. As evidências ficam em `evidence/2026-11-26/v16-credits-navio/`.

### Créditos reais em PT-BR

Em 2026-11-26, o piloto recebeu o título **Créditos** e os rótulos de 24 grupos. O gerador conserva a ordem e todos os bytes das linhas de atribuição de cada grupo. O bloco continua com 886 bytes, incluindo os separadores originais, e os limites do roteiro de rolagem permanecem nos mesmos endereços. A fonte reaproveita o **ç** original e ganhou um **ã** em uma célula vazia.

Dois processos Windows sem janela retomaram o mesmo estado isolado no décimo golpe de King K. Rool, no quadro 231.354, e repetiram o [roteiro de encerramento](../recipes/usa-rev1/campaign-to-ending-title.inputs) até 254.444. Os 25 rótulos apareceram completos no buffer de sprites. As 248 aparições de linhas de atribuição amostradas preservaram os caracteres e as posições. As capturas confirmaram o desenho dos acentos e o encaixe do texto na cena.

Dos 69 pontos comparados, os 57 quadros com diferença visual ficaram na rolagem dos créditos reais. As imagens e os indicadores de jogo coincidiram na volta ao título. Nessa tela, a diferença de WRAM ficou na faixa do buffer de sprites nos quadros 251.294 e 254.444. Os saves finais de 2.048 bytes foram idênticos. Os 67 testes Python, os três alvos do CTest de cada compilação e os três pontos da regressão de boot passaram. As evidências ficam em `evidence/2026-11-26/v16-creditos-reais/`.

### Apresentação do elenco em PT-BR

Em 2026-11-26, o piloto recebeu sete títulos de grupo e quatro falas do Cranky. As traduções preservam a provocação do Cranky, incluindo a única vida e a marca de menos de uma hora. Os 36 nomes próprios continuam com os bytes de texto originais. Cada tradução ocupa o tamanho da linha original, mantém seu ponteiro e seu terminador e usa os glifos acentuados da fonte de diálogos.

Dois processos Windows sem janela retomaram o mesmo estado isolado no décimo golpe de King K. Rool, no quadro 231.354, e repetiram o [roteiro de encerramento](../recipes/usa-rev1/campaign-to-ending-title.inputs) até 254.444. O buffer de sprites confirmou conteúdo e encaixe dos 11 textos traduzidos e grafia, ordem e posição dos 36 nomes.

Dos 239 quadros comparados, os 29 com diferenças visuais mudaram apenas na faixa da legenda do elenco, entre as linhas 200 e 207. As capturas dos créditos reais e da tela de título coincidiram. A WRAM divergiu no início dos créditos, no quadro 245.894, e coincidiu nas medições a partir de 250.844. Os saves finais de 2.048 bytes ficaram idênticos. Os 68 testes Python, os três alvos do CTest de cada build e os três pontos da regressão de boot passaram. As evidências locais estão em `evidence/2026-11-26/v16-elenco/`.

## Auditoria de cobertura do piloto (V15)

Em 2026-11-23, o verificador comparou os 346 registros do catálogo privado com os 226 intervalos do manifesto PT-BR. Para cada registro, o relatório contou coincidências exatas de início e fim, outras sobreposições e ausência de sobreposição. O executável sem janela confirmou a identidade do conjunto de alterações do manifesto ao rodar 600 quadros com a Rev 1.

| Grupo inventariado | Registros | Com rascunho | Intervalo exato no manifesto | Situação |
| --- | ---: | ---: | ---: | --- |
| Diálogos | 217 | 217 | 217 | O piloto cobre os intervalos das falas da Candy, do Funky e do Cranky. A revisão em contexto segue na V16. |
| Nomes do mapa | 50 | 0 | 0 | Preservados pela política editorial. |
| Apresentação do elenco | 47 | 0 | 0 | Cobertura de títulos e frases a revisar. |
| Créditos falsos e reais | 32 | 0 | 0 | A revisão da referência e a prévia no navegador estão registradas acima. A integração em jogo segue pendente. |

Nenhum registro teve sobreposição parcial ou com intervalo de tamanho diferente. Nove regiões do manifesto ficam fora desses registros. Os rótulos gráficos e a revisão de telas têm evidências próprias. O título interno do menu de salvamento da Candy apareceu em inglês na validação de Monkey Mines. A revisão desse título deve preservar o nome completo do local no mapa. [Piloto dos menus](16-PILOTO-PT-BR.md) · [Visita à Candy](32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#visitas-de-serviço-em-monkey-mines)

O escopo do resultado são os intervalos da Rev 1 contidos no catálogo. A presença no manifesto confirma a cobertura estrutural, e a aceitação da localização exige leitura em contexto, revisão de acentos e verificação do encaixe na tela.

```powershell
$catalogo = 'experimental/usa-rev1/pt-BR'
python -B scripts/check_ptbr_catalog.py --rom 'Donkey Kong Country (USA) (Rev 1).sfc' `
    --original "$catalogo/catalog-initial.json" --draft "$catalogo/catalog-draft-16.json" `
    --pilot-manifest "$catalogo/menu-pilot/manifest.json"
```

O campo `pilot_coverage` contém contagens por grupo e por tipo de correspondência. O verificador rejeita um manifesto de outra ROM e intervalos inválidos ou sobrepostos. A suíte Python passou com 62 testes. Evidências locais em `evidence/2026-11-23/v15-cobertura/`.

## Título do menu de salvamento da Candy (V16)

A inspeção da visita em Monkey Mines confirmou três elementos distintos. A saudação da Candy aparece em PT-BR, o título dentro do menu de slots aparece em inglês e o mapa exibe **Candy's Save Point**. A proposta de rótulo para o menu é **Salvar com a Candy**. A revisão deve manter o nome completo do ponto no mapa e conferir o encaixe do título acima dos slots. [Visita em Monkey Mines](32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#visitas-de-serviço-em-monkey-mines)

O verificador usa a receita curta de QA da Candy nas duas compilações existentes. Cada captura começa em um perfil vazio. Ele compara os quadros da fala, do menu e da volta ao mapa e conta os pixels alterados na faixa reservada ao título. O mapa desse ensaio rápido é o do primeiro mundo. A inspeção de Monkey Mines segue como referência da visita pela rota da campanha.

```powershell
python -B scripts/verify_ptbr_candy_ui.py --rom 'Donkey Kong Country (USA) (Rev 1).sfc' `
    --out evidence/revisao-menu-candy
```

O diretório de saída deve ser novo. As capturas do framebuffer, o manifesto da execução e os saves criados pelo ensaio ficam em `evidence/`.

Em 2026-11-23, duas rodadas produziram os mesmos resultados por build:

| Quadro | Cena | Comparação entre a versão base e o piloto |
| ---: | --- | --- |
| 4.440 | Fala da Candy | 1.498 pixels diferentes, todos dentro da faixa de diálogo. |
| 4.800 | Menu de salvamento | Zero pixels diferentes, inclusive na faixa do título. |
| 4.936 | Volta ao mapa | Zero pixels diferentes. Os arquivos de save de 2.048 bytes coincidiram entre si e com o relatório da SRAM. |

A cadeia digital de áudio coincidiu até o quadro 4.800 e divergiu até 4.936 após a confirmação do slot. O número de quadros com áudio ativo foi igual. A causa e o efeito audível ficam para a regressão V17. A revisão confirmou o título em inglês no build atual. A troca do rótulo em jogo e a conferência do novo desenho continuam na V16. Os 62 testes Python passaram. Evidências locais em `evidence/2026-11-23/v16-candy-ui/`.

A V17 localizou a primeira diferença entre os quadros 4.832 e 4.835 e mediu o deslocamento na volta ao mapa. [Comparação quadro a quadro](32-CAMPANHA-PT-BR-AUDIO-E-PROGRESSO.md#diferença-digital-após-salvar-na-candy-v17).

### Título integrado no piloto

Em 2026-11-26, o piloto passou a exibir **SALVAR COM A CANDY** acima dos slots. O gerador usa a fonte do piloto e os tiles exclusivos do título. O mapa da Candy recebe sua própria faixa de tiles em `0x31C887–0x31C987`. Os glifos ficam nos gráficos compartilhados com a seleção de arquivo, fora dos tiles usados pelos retratos dos slots e pelo menu de seleção. **Candy's Save Point** permanece com o nome original no mapa.

No quadro 4.800, os 1.594 pixels diferentes ficaram na faixa do título. A leitura da captura confirmou o texto inteiro acima dos slots. A WRAM, a SRAM e a cadeia de áudio coincidiram com as do piloto anterior na fala, no menu e na volta ao mapa. As capturas da seleção de arquivo e dos modos de jogo foram idênticas às do piloto anterior. A versão base e o novo piloto gravaram o mesmo save de 2.048 bytes.

O teste de persistência confirmou o save e a reabertura a frio em processos novos no executável Windows e no runner sem janela. Os 65 testes Python e os três alvos do CTest de cada compilação passaram. As evidências ficam em `evidence/2026-11-26/v16-candy-title/`. A revisão de elenco e créditos continua em V15–V16.

## Cobertura consolidada e pendências

Em 2026-11-28, o verificador cruzou os 346 registros do inventário inicial com as 242 regiões do manifesto do piloto. O executável sem janela registrou o mesmo SHA-256 do conjunto de alterações (`68a14ea6659b0bdf2da020517a67f5675afbc807d9ed17a4fd88a75c18d7eaee`) ao rodar 600 quadros com a ROM USA Rev 1. Os campos de revisão do rascunho local descrevem o inventário editorial de origem. As contagens abaixo vêm do manifesto e das verificações em jogo.

| Grupo | Localizados | Preservados | Evidência |
| --- | ---: | ---: | --- |
| Diálogos | 217 | 0 | 8 da Candy, 13 do Funky e 196 do Cranky, incluindo 27 dicas de fase. Cada registro tem um intervalo exato no manifesto. [Diálogos do Cranky](30-DIALOGOS-CRANKY-PT-BR.md) |
| Mapa | 0 | 50 | 49 nomes e o marcador reservado `ERROR`. Os 50 intervalos estão fora das regiões alteradas. |
| Apresentação do elenco | 11 | 36 | Sete títulos e quatro falas cobertos por intervalos exatos. Os outros 36 registros são nomes próprios. [Elenco](#apresentação-do-elenco-em-pt-br) |
| Créditos | 32 | — | Sete registros no navio e 25 no encerramento, agrupados em dois intervalos. Os rótulos foram localizados e as atribuições preservadas. [Navio](#créditos-do-navio-em-pt-br) · [Encerramento](#créditos-reais-em-pt-br) |
| **Total no inventário inicial** | **260** | **86** | **346 registros** |

Doze regiões do manifesto ficam fora do catálogo inicial. Elas sustentam os seis rótulos gráficos da [interface revisada](16-PILOTO-PT-BR.md#revisão-da-seleção-de-jogo-e-de-jogadores) e os glifos usados pelo piloto. A cobertura dos 346 registros se refere apenas aos quatro blocos catalogados.

### Textos gráficos confirmados na auditoria

| Prioridade | Texto | Onde foi confirmado | Próxima ação |
| --- | --- | --- | --- |
| Alta | **GAME OVER** | Após perder a última vida em Jungle Hijinxs, quadro 5.073. O ensaio partiu do quadro 4.500 com uma cópia de QA preparada para a última vida. | Localizado como **FIM DE JOGO**, com perda da última vida e volta ao título verificadas. [Resultado](#tela-de-fim-de-partida-em-pt-br) |
| Média | **PRESENTS** | Abaixo da marca Nintendo na abertura, quadros 360–600 amostrados. | Localizado como **APRESENTA**. [Resultado](#abertura-em-pt-br) |
| Média | **EXIT** | Placa de saída de Jungle Hijinxs, a partir do quadro 7.950 no roteiro. | Localizada como **SAÍDA** e conferida também em Ropey Rampage. [Resultado](#placa-de-saída-em-pt-br) |
| Média | **STOP** e **GO** | Dois estados do tonel de Stop & Go Station, nas capturas `trio-stop` e `before-toggle`. | Localizados como **PARE** e **SIGA**. A troca foi conferida durante a travessia. [Resultado](#tonel-de-stop--go-station-em-pt-br) |
| Baixa | **Caves** | Placas nos mapas de Kongo Jungle, Gorilla Glacier, Kremkroc Industries Inc. e Chimp Caverns. | Localizadas como **GRUTAS** e conferidas nos quatro mapas. [Resultado](#placas-de-cavernas-em-pt-br) |
| Baixa | **Mine**, **Exit** e **...rance** | Letreiros fixos ao redor da mina no mapa de Chimp Caverns. | Localizados como **MINA**, **SAÍDA** e **...RADA** e conferidos em jogo. [Resultado](#placas-da-mina-em-chimp-caverns-em-pt-br) |

Foram inspecionados também os seis mapas de mundo, o mapa geral, uma sala de bônus de Jungle Hijinxs e a volta ao título. As marcas Nintendo e Rareware, o nome do jogo, os nomes próprios das áreas e o nome **Kong's Banana Hoard** na placa do depósito seguem a regra editorial de preservar nomes. **Depósito de bananas** descreve o local na fala do Cranky.

O piloto de 17/12/2026 (`1fbb3b2f…`) incorpora os ajustes de Orang-utan Gang, Poison Pond e Tanked Up Trouble. Ryan aprovou a tradução das 27 dicas dos seis mundos em 17/12/2026, após a apresentação da galeria de `dicas-finais-1844` (`45ad98f`). [Conferência das três dicas](05-VALIDACAO.md#três-dicas-revisadas-no-piloto-2026-12-17)

Ryan aprovou o destaque dos menus e a abertura em janela (P18) em 2026-12-14. Em 2026-12-17, as 27 dicas de fase do Cranky (`P23–P28`) passaram por revisão completa de gramática, alinhamento simétrico e altura uniforme dos glifos `á`, `é` e `ó` na fonte 2bpp compartilhada (`patchset_sha256` `7d3a16b14dd19f0c5a8f03ff142bcaedfa24139de64a0cf0b07eb5c24bbf17e5`), com regressão integral aprovada (`evidence/2026-12-17/pt-BR/cranky-tips-review/`). O aceite de P23–P28 consta na revisão acima. Os textos gráficos confirmados nesta auditoria foram localizados e verificados em capturas nativas. [Registro do aceite](16-PILOTO-PT-BR.md#aceite-visual-dos-menus-e-da-abertura)

Para reproduzir a conferência estrutural, use o comando da [auditoria de 23/11](#auditoria-de-cobertura-do-piloto-v15) com o manifesto do build atual. O ensaio visual em Jungle Hijinxs usou o início do [roteiro da campanha](../recipes/usa-rev1/campaign-to-ending-title.inputs). Os 68 testes Python passaram. O relatório em JSON e as capturas ficam em `evidence/2026-11-28/v15-v16-cobertura/`.

## Tela de fim de partida em PT-BR

Em 2026-11-28, o piloto passou a exibir **FIM DE JOGO** ao perder a última vida. A ilustração e o letreiro inglês compartilham os mesmos tiles na arte original. O novo letreiro ocupa duas faixas pretas, com um recorte central da ilustração emoldurado entre elas.

O gerador confere os dois carregamentos da USA Rev 1 e reaproveita tiles que ficaram livres com a mudança de layout. O manifesto acrescenta as regiões `0x387728–0x387E28` para o mapa de tiles e `0x0468AA–0x04ACAA` para os gráficos. As 242 regiões anteriores coincidem com o manifesto anterior. Os dados do piloto são gerados localmente e aplicados à cópia em memória.

O [roteiro de 12.085 quadros](../recipes/usa-rev1/game-over-return.inputs) começa no menu em perfis novos, entra em Jungle Hijinxs em um jogador e perde as vidas em seis tentativas. No quadro 9.384, **FIM DE JOGO** estava visível. Um toque em Start iniciou a volta e o roteiro confirmou a tela de título no quadro 12.085. A versão base e o piloto coincidiram no framebuffer final, na WRAM, na VRAM, na SRAM e na cadeia de áudio do percurso.

Um segundo ensaio partiu de uma cópia de QA em Jungle Hijinxs antes da última perda. Foram comparados 27 pontos do piloto anterior e do atual. A WRAM e a SRAM coincidiram nos 27, e a única diferença de imagem nas amostras foi na tela de fim de partida. As saídas independentes com Start e B voltaram ao título e permitiram reabrir a seleção de jogo.

Para repetir, use o comando da seção [Repetir o percurso](31-INICIO-CAMPANHA-PT-BR.md#repetir-o-percurso) com o roteiro acima, 12.085 quadros e um perfil novo. O roteiro tem SHA-256 `100aa80fea4878c8fe8df86af72679793126382596c5ff2db4bb78c022ab0fb3`. Passaram os 70 testes Python e os três alvos do CTest de cada compilação. As capturas e os relatórios ficam em `evidence/2026-11-28/v16-fim-de-jogo/`.

## Abertura em PT-BR

Em 2026-11-28, o piloto passou a exibir **APRESENTA** abaixo do logo da Nintendo. O letreiro usa letras em pixels com os tons claros da própria cena. O gerador reaproveita os tiles exclusivos da faixa de legenda e conserva os tiles utilizados pelo logo.

Na USA Rev 1, o gerador confere o carregamento do mapa e as duas transferências dos gráficos da abertura. O manifesto acrescenta o mapa da faixa em `0x26C124–0x26C224` e seus gráficos em `0x26E0A4–0x26E4C4`. As 244 regiões já existentes coincidem com as do piloto anterior.

Dois processos Windows sem janela, com perfis vazios, compararam 20 capturas do piloto anterior e do atual. As seis diferenças de imagem ficaram na faixa do letreiro, entre os quadros amostrados 360 e 630, com limites de 74 a 181 em X e de 111 a 139 em Y. O logo e o brilho da Nintendo coincidiram. Também coincidiram a cena da Rareware, a animação do Cranky, a tela de título, a seleção de jogo e de jogadores e a chegada ao mapa de Kongo Jungle no quadro 4.900. A WRAM e a SRAM coincidiram nos 20 pontos.

O [verificador de menus](16-PILOTO-PT-BR.md#reproduzir-os-testes) agora inclui o quadro 600 da abertura. Na comparação com a versão base, o quadro registrou 2.553 pixels alterados dentro da faixa, com estado do jogo e cadeia digital de áudio iguais. Passaram os 71 testes Python e os três alvos do CTest em cada compilação. As capturas e resultados ficam em `evidence/2026-11-28/v16-abertura/`.

## Placa de saída em PT-BR

Em 2026-11-29, a placa passou a exibir **SAÍDA**. O gerador aplica letras estreitas acompanhando a inclinação da placa e deixa espaço acima do Í. A madeira, o poste e a transparência do sprite vêm da ROM local. A alteração ocupa os 448 bytes dos gráficos da placa de saída, em `0x022D0C–0x022ECC`. As 246 regiões anteriores do manifesto coincidiram com as do piloto anterior.

O [roteiro da campanha](../recipes/usa-rev1/campaign-to-reptile-rumble.inputs) partiu do menu com perfis isolados. A comparação com o piloto anterior confirmou o texto em Jungle Hijinxs nos quadros 7.950 e 8.050 e em Ropey Rampage nos quadros 12.350, 12.550 e 12.750. As diferenças de imagem ficaram no letreiro. A WRAM e a SRAM coincidiram nos oito pontos inspecionados, incluindo as voltas ao mapa nos quadros 8.659 e 13.121. Ropey Rampage ficou selecionada ao final, com três vidas e 69 bananas.

O teste sem janela da base e do piloto até o quadro 13.121 confirmou a mesma imagem final, WRAM, SRAM e cadeia de áudio. O total bruto de VRAM diferiu. O teste de abertura do executável Windows rodou 120 quadros com um perfil de QA, áudio disponível e saída normal. Os binários verificados foram copiados para `build/ptbr-pilot`, o caminho do atalho habitual. Passaram os seis pontos do verificador de menus, os 72 testes Python e os três alvos CTest em cada configuração. As capturas e resultados ficam em `evidence/2026-11-29/v16-placa-saida/`.

Para repetir o percurso, use o [comando de replay](31-INICIO-CAMPANHA-PT-BR.md#repetir-o-percurso) com um dos quadros acima e um perfil novo. O piloto deste ensaio foi recompilado em Windows com Clang 23.1.6 do LLVM MinGW UCRT já presente no E: e CMake portátil 3.31.6, pois o MSVC e o CMake do ambiente anterior estavam indisponíveis. O caminho do CMake portátil é `experimental/usa-rev1/toolchain/cmake-3.31.6-windows-x86_64/bin/`.

## Tonel de Stop & Go Station em PT-BR

Em 2026-11-29, o tonel recebeu os rótulos **PARE** e **SIGA**. O gerador redesenha o letreiro nos gráficos de cada estado e preserva a silhueta e as paletas. A alteração acrescenta ao manifesto 608 bytes em `0x381428–0x381688` para o estado vermelho e 608 bytes em `0x227D18–0x227F78` para o estado verde. As 247 regiões anteriores coincidiram com as do piloto anterior.

Dois processos de QA restauraram o mesmo snapshot isolado no mapa de Monkey Mines, no quadro 50.416, e executaram o restante do [roteiro de Stop & Go Station](../recipes/usa-rev1/campaign-to-millstone-mayhem-map.inputs). **SIGA** apareceu no quadro 53.291 antes do acionamento, **PARE** no quadro 53.367 após o acionamento, e **SIGA** voltou a aparecer no quadro 54.052. A saída e a seleção final de Millstone Mayhem coincidiram nos quadros 55.149 e 55.451, com cinco vidas e 93 bananas.

Nos 21 pontos comparados, a WRAM, a SRAM, a paleta e os atributos de sprite coincidiram. As diferenças de imagem ficaram na faixa do letreiro. A rota foi testada sem janela. A abertura do novo executável Windows rodou 120 quadros em um perfil de QA, com dispositivo de áudio reconhecido e cadência de 60,0988 Hz. Os binários verificados estão no caminho do atalho habitual. Passaram os seis pontos do verificador de menus, os 73 testes Python e os três alvos CTest. As capturas e resultados ficam em `evidence/2026-11-29/v16-tonel-stop-go/`.

## Placas de cavernas em PT-BR

Em 2026-11-30, quatro placas genéricas **Caves** receberam o letreiro **GRUTAS**. A escolha cabe na placa menor com espaço entre as letras. O gerador usa os tons de madeira de cada placa e acompanha a inclinação do letreiro. Os 38 tiles alterados acrescentam 1.216 bytes ao manifesto. As 249 regiões anteriores, os mapas de tiles e as paletas coincidiram.

| Mapa | Quadro conferido | Fase selecionada | Pixels alterados |
| --- | ---: | --- | ---: |
| Kongo Jungle | 4.020 | Jungle Hijinxs | 221 |
| Gorilla Glacier | 98.116 | Snow Barrel Blast | 213 |
| Kremkroc Industries Inc. | 137.241 | Oil Drum Alley | 119 |
| Chimp Caverns | 185.078 | Tanked Up Trouble | 180 |

O teste de Kongo Jungle partiu do menu com o [roteiro de abertura](../recipes/usa-rev1/boot-to-jungle.inputs). Nos outros três casos, o piloto anterior e o atual retomaram o mesmo snapshot de QA no mapa geral. O botão B abriu o mapa local. As 12 capturas coincidiram em WRAM, SRAM, paleta e atributos de sprite. As diferenças na VRAM e na imagem ficaram nos pixels previstos de cada placa. O mapa geral e a entrada em Jungle Hijinxs ficaram visualmente idênticos.

O percurso foi reproduzido sem janela. O executável Windows passou pelo teste de abertura de 120 quadros com áudio reconhecido e cadência de 60,0988 Hz. Os binários verificados estão no caminho do atalho habitual. Passaram os 74 testes Python, os três alvos CTest e os seis pontos do verificador de menus. As capturas e a comparação ficam em `evidence/2026-11-30/v16-placas-cavernas/`.

## Placas da mina em Chimp Caverns em PT-BR

Em 2026-12-10, os três letreiros fixos ao redor da mina no mapa de Chimp Caverns receberam localização no piloto PT-BR: **Mine** passou a **MINA**, **Exit** passou a **SAÍDA** (com acento agudo acima do Í e tinta vermelha uniforme) e o trecho visível **...rance** (atrás da escada) passou a **...RADA**.

O gerador preserva todas as 287 regiões anteriores do manifesto e acrescenta 11 regiões em Chimp Caverns (uma palavra de tilemap de 2 bytes em `0x11056E` para estender a paleta vermelha à margem direita da placa `SAÍDA` sem alterar o fundo, e 10 tiles de 32 bytes somando 320 bytes). Todos os nomes próprios do mapa — inclusive **Chimp Caverns** e **Tanked Up Trouble** — foram preservados.

A comparação antes/depois a partir do snapshot do mapa geral (`chimp-caverns-no-mapa-geral.snap`, entrada com B no quadro `185.078` e estabilização no quadro `185.198`) e dos mapas de Kongo Jungle, Gorilla Glacier e Kremkroc Industries Inc. confirmou WRAM, SRAM, CGRAM e OAM idênticos em todas as 12 capturas, zero pixels alterados fora de Chimp Caverns e exatamente 210 pixels alterados nos 10 tiles previstos dentro da caixa `(120, 136, 192, 181)`. O comparador visual ampliado foi inspecionado em `evidence/2026-12-10/v16-placas-chimp/placas-chimp-em-jogo.png`.

Passaram os 75 testes Python, os três alvos CTest, os seis pontos do verificador de menus e a auditoria V15 com 298 regiões no manifesto (`patchset_sha256` `2e013111c15446a28bca6621c7371383bee3bda4098ab8e8a24406f9c31083d9`). As capturas e logs ficam em `evidence/2026-12-10/v16-placas-chimp/`.

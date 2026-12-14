# Primeiro piloto PT-BR dos menus

Entrega experimental de 2026-11-05, separada da versão habitual. Traduz cinco rótulos gráficos das telas de seleção de jogo e de jogadores. A tradução completa, as falas e a campanha continuam pendentes.

Atualização de 2026-11-06: o mesmo build separado também recebeu duas falas da Candy. O relatório abaixo preserva a entrega inicial dos menus; a nova fonte, os acentos e os testes de diálogo estão em [Falas da Candy](17-CANDY-PT-BR.md).

## Abrir o piloto

Executar **Testar DKC - PT-BR.cmd** na raiz do projeto. O atalho abre build/ptbr-pilot/DKC-Rev1-PTBR-Piloto.exe pelo boot normal. Se precisar compilar, usar scripts/build_ptbr_pilot.ps1; o script gera os gráficos privados a partir da ROM Rev 1 conferida e usa outra pasta de build.

O piloto usa data/usa-rev1-ptbr-pilot/saves/ para progresso próprio. Não carrega automaticamente o save pessoal da versão habitual. Jogar DKC.cmd continua usando o executável e o perfil anteriores. Controles, F6, F11 e velocidade permanecem iguais.

| Local | Texto do piloto |
| --- | --- |
| Letreiro abaixo da Nintendo na abertura | APRESENTA |
| Seleção de arquivo | SELEÇÃO DE JOGO |
| Ação de apagar | APAGAR JOGO |
| Um jogador | 1 JOGADOR |
| Competição | 2 JOGADORES / COMPETIÇÃO |
| Equipe | 2 JOGADORES / EQUIPE |
| Título interno do menu de salvamento | SALVAR COM A CANDY |
| Fim de partida | FIM DE JOGO |
| Placa de saída nas fases | SAÍDA |
| Tonel de Stop & Go Station | PARE em vermelho e SIGA em verde |
| Placas de cavernas em quatro mapas | GRUTAS |
| Placas da mina em Chimp Caverns | MINA, SAÍDA e ...RADA |

Em 2026-11-26, o piloto recebeu o título da Candy com uma sexta região de interface. O título usa um tilemap próprio e reaproveita tiles exclusivos nos gráficos da seleção de arquivo. A validação conferiu os slots, a volta ao mapa e a reabertura do save. [Resultado da integração](15-PT-BR.md#título-integrado-no-piloto)

As opções mantêm suas ações originais. O piloto não acrescenta um seletor de idioma: a arte contém um rótulo de idioma não exposto nessa tela da USA Rev 1, e desenhá-lo como opção nova seria enganoso. Apagar continua sendo uma ação destrutiva do jogo; não é necessário apagar um arquivo para avaliar o texto.

## Como foi integrado

Os textos desses menus são gráficos em tiles de 4 bits por pixel. A fonte reaproveitada foi localizada na Rev 1 em 0x3887B2, com ponteiro DMA conferido em 0x39AA62. O endereço da referência v1.0, 0x3887AF, não corresponde ao início correto na nossa ROM. Foram reconstruídos glifos de Ã e Ç dentro da célula; outros acentos ainda não são suportados por este piloto.

A fonte original é de 8×8 pixels. O piloto usa células de 8×16, com ajuste de altura para os acentos. Os desenhos dos Kongs são preservados. A camada de brilho da seleção de jogadores usa agora os mesmos glifos em português, posicionados conforme o deslocamento vertical do jogo em cada modo.

O gerador produz um cabeçalho privado com sete regiões de gráficos e tilemaps de interface. A compilação experimental verifica a ROM original, valida o hash de cada região e aplica os dados de interface à cópia em memória antes de inicializar o runtime.

| Dados em memória | Intervalo de arquivo, fim exclusivo |
| --- | --- |
| Seleção de arquivo: mapa | 0x31C2C7–0x31C887 |
| Menu de salvamento da Candy: título | 0x31C887–0x31C987 |
| Seleção de arquivo: gráficos | 0x31C987–0x31EA67 |
| Seleção de jogadores: mapa | 0x2F86BE–0x2F8DBE |
| Seleção de jogadores: gráficos | 0x2F8DBE–0x2FB29E |
| Seleção de jogadores: mapa do brilho | 0x2FB29E–0x2FB89E |
| Seleção de jogadores: glifos do brilho | 0x2FB89E–0x2FE4BE |

CMake mantém DKC_BUILD_PTBR_PILOT desligado por padrão. O build separado liga a opção e declara a dependência explícita do cabeçalho gerado, para recompilar quando os gráficos mudarem. Dados derivados, capturas e binários permanecem privados.

## Verificação

- Build Release do piloto concluído; 12 testes Python passaram, incluindo proteção de nomes, limites do layout, encoding planar e rejeição de ponteiro incompatível.
- Nas capturas nativas de 1.700 e 2.300 quadros, os novos textos e acentos foram inspecionados. WRAM, cadeia de áudio, passos interpretados e contagens coincidiram com a versão habitual; diferenças visuais ficaram restritas às regiões previstas de texto.
- Após a mesma receita de 4.800 quadros, na entrada da fase, imagem, WRAM e áudio coincidiram com a referência. Nenhum pixel diferente nessa captura de gameplay.
- Conferidas as quatro regiões do inventário anterior e os tiles usados pelos Kongs: bytes originais preservados.
- Na versão final do piloto, um par de salvar na Candy e reabrir em novos processos passou, comparando aplicativo, runner e disco. Os perfis eram exclusivos de QA; não foi usado save pessoal nem snapshot. Três pares também passaram em versões preliminares, mas não substituem a conferência final identificada.
- ROM e executável habitual permaneceram com os mesmos hashes. Nenhuma nova ferramenta instalada.

As capturas vêm do framebuffer nativo, e os testes de janela de QA são ocultos. Falta o aceite humano da apresentação ao vivo e da leitura no tamanho usado pelo jogador. A tipografia ainda pode receber ajuste. O suporte a controles físicos e uma campanha completa em dois jogadores não foram validados nesta entrega.

Evidências finais privadas: evidence/2026-11-05/pt-BR/menu-pilot/verified-comparison/, verified-saves/, unit-tests.log e build.log. Resultados de protótipos anteriores ficam separados e não devem ser usados como capturas da versão final.

## Reproduzir os testes

```powershell
./scripts/build_ptbr_pilot.ps1
python -m unittest discover -s tests -p 'test_ptbr*.py' -v
python scripts/verify_ptbr_menu_pilot.py --rom 'Donkey Kong Country (USA) (Rev 1).sfc' --out evidence/ptbr-menu-check
python scripts/verify_rev1_saves.py --rom 'Donkey Kong Country (USA) (Rev 1).sfc' --out evidence/ptbr-save-check --build-dir build/ptbr-pilot --desktop-name DKC-Rev1-PTBR-Piloto.exe --repeats 1
```

Os verificadores recusam reutilizar diretórios de saída. Fechar o piloto antes de recompilar ou iniciar o verificador de saves, pois o log e o executável pertencem à mesma pasta de build. A versão habitual pode continuar instalada.

O verificador de menus também confere a faixa **APRESENTA** no quadro 600 da abertura. [Resultado da abertura](15-PT-BR.md#abertura-em-pt-br)

## Revisão da seleção de jogo e de jogadores

Em 2026-11-27, as capturas de QA mostraram **1 JOGADOR** iluminado mesmo após escolher outro modo no piloto. O gerador passou a usar a mesma paleta de repouso nas três linhas e reconstruiu o mapa e os glifos de brilho em português. O jogo usa sua rotina original de HDMA para exibir o brilho na linha ativa. Os glifos de destaque mantêm tons distintos no corpo e no contorno para preservar a leitura das letras e dos acentos.

O verificador reproduziu seleção de jogo, seleção de cada um dos três modos e entrada na primeira fase. Cada captura da seleção mostrou brilho em uma única linha. A ordem foi **1 JOGADOR**, **COMPETIÇÃO** e **EQUIPE**. A comparação com a versão base confirmou o mesmo estado e a mesma sequência digital de áudio nesses pontos.

A matriz complementar cobriu 14 pontos no Windows sem janela. Conferiu a navegação pelos três slots, a ativação e o cancelamento de **APAGAR JOGO**, e a exclusão de uma cópia isolada de QA. O cancelamento conservou o arquivo de 2.048 bytes. Os três modos entraram em Kongo Jungle com o índice esperado, e um terceiro toque para baixo voltou ao modo de um jogador. Imagem, estado, áudio e save coincidiram entre as versões após a confirmação de cada modo. O ensaio começa no boot e termina no mapa ou na primeira fase, conforme o roteiro. Os testes de dois jogadores cobrem a seleção e a entrada no mapa.

Passaram os 68 testes Python, os três alvos do CTest de cada build e os cinco pontos do verificador de menus. As evidências ficam em `evidence/2026-11-27/v16-menus/`. O aceite visual ao vivo continua no P18.

## Retoques de legibilidade de 14 de dezembro

As capturas de aceite mostraram um contorno duplo na opção em destaque. A camada de brilho reutilizava também os pixels deslocados da sombra. O gerador passou a iluminar somente os pixels do traço principal, incluindo os acentos. Na abertura, **APRESENTA** ganhou traços mais firmes, mais espaço entre as letras e uma sombra curta abaixo de cada traço.

O verificador comparou a forma do brilho com a do texto em repouso nos três modos. Nos quadros 2.300, 2.380 e 2.460, o brilho coincidiu com os 450, 1.100 e 894 pixels dos traços, respectivamente. As diferenças contra o candidato anterior ficaram no letreiro e na opção ativa de cada captura. A seleção de arquivo e a primeira fase coincidiram. Os seis pontos do verificador preservaram o estado do jogo e a cadeia digital de áudio. O logo da Nintendo coincidiu no quadro 600.

Passaram 75 testes Python, os dois alvos nativos de controle e renderização e a abertura portátil de 120 quadros no host local. As capturas e os relatórios ficam em `evidence/2026-12-14/menu-abertura/`.

### Aceite visual dos menus e da abertura

Em 2026-12-14, Ryan aprovou em janela o destaque em **1 JOGADOR**, **COMPETIÇÃO** e **EQUIPE** e a leitura do novo **APRESENTA**. A sessão usou o perfil isolado `QA-1-Menus-Limpo` no Windows e o executável do candidato `2c81bb4`, com SHA-256 `747738c789629b28c000620b2dc91b64ba74cfd447db3ce46a300dbe1aeac9ac`. O resultado conclui o P18. O aceite das 27 dicas segue nos itens P23–P28.

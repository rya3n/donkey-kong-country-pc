# Créditos, procedência e publicação

Este inventário registra os avisos encontrados nos projetos consultados. Não altera as licenças originais nem atribui uma única licença a todo o conjunto.

## Bases utilizadas

| Componente | Procedência | Aviso encontrado |
| --- | --- | --- |
| DKC1Recomp | [elliotttate/DKC1Recomp](https://github.com/elliotttate/DKC1Recomp) | Código de host e ferramentas identificado como MIT |
| snesrecomp | [elliotttate/snesrecomp](https://github.com/elliotttate/snesrecomp) | PolyForm Noncommercial 1.0.0 e avisos próprios |
| Metadados estruturais | [Yoshifanatic1/Donkey-Kong-Country-1-Disassembly](https://github.com/Yoshifanatic1/Donkey-Kong-Country-1-Disassembly) | Procedência GPL-3 descrita nos avisos do DKC1Recomp |
| SDL2 e miniz | Dependências descritas em `upstream/third_party/windows/README.md` | zlib e MIT, respectivamente |
| Integrações adicionais | `upstream/THIRD_PARTY_NOTICES.md` e avisos do pacote | Preservar os textos de cada componente usado |

Donkey Kong Country e seus elementos pertencem aos respectivos titulares. Este é um projeto de fãs e estudo, sem vínculo oficial com Nintendo ou Rare. A ROM local não faz parte do código público do projeto.

## Política proposta para o repositório

Publicar nossa documentação e, quando existirem, scripts e alterações próprias com sua procedência. Para a preparação inicial foi adotado um clone independente documentado, controlado por URL e revisões em config/upstream.lock.json. O diretório upstream/ contém um repositório Git próprio e permanece ignorado, preservando a procedência dos autores.

Manter fora da publicação ROMs, gráficos e áudio extraídos, fontes geradas da ROM, saves privados, estados, capturas do jogo, arquivos de download e binários baixados. Para uma futura distribuição de binários, realizar uma revisão específica de conteúdo e avisos; a autorização para um repositório público não significa que um pacote já tenha sido preparado.

Nenhuma licença foi escolhida para o nosso material novo nesta etapa. Não substituir ou remover licenças de terceiros.

## Integração experimental Rev 1

O novo alvo referencia headless_host.c e input_playback.c do clone DKC1Recomp e adapta seu agendamento de quadros e HDMA em runner/usa_rev1.c. O aviso MIT dos autores está preservado em third_party/DKC1Recomp-LICENSE.txt. O runtime é consumido do submódulo fixado, com suas licenças e avisos próprios; o aviso MIT do host não relicencia a engine.

Na etapa de persistência, também foi integrado desktop_sram.c do mesmo clone MIT, sem modificar sua fonte. O fixture de Candy de upstream/docs/INGAME_SAVES.md orientou o novo teste da Rev 1. A camada própria acrescenta diretório por perfil, backup e reserva do gravador; saves e capturas de QA permanecem locais.

A nova configuração começa pelos vetores da ROM Rev 1. Nenhum trecho do disassembly GPL consultado foi copiado para esses arquivos; sua consulta como referência permanece creditada. Fontes C derivadas da ROM, funcs.h gerado, perfis privados, imagens e executáveis ficam ignorados. O repositório publica apenas o host, configuração, receita de botões, scripts e documentação selecionados.

## Conferência antes da publicação

1. Escolher e verificar o destino público correto.
2. Conferir a lista exata de arquivos e o histórico que serão enviados.
3. Confirmar que conteúdo local do jogo e credenciais não aparecem nesse conjunto.
4. Preservar créditos, revisões e avisos dos componentes efetivamente incluídos.
5. Fazer o README descrever o estado real: documentação, build ou versão testada.
6. Abrir o repositório publicado e verificar arquivos e visibilidade.

## Beta 2 para Windows

A [v0.1.0-beta.2](https://github.com/rya3n/donkey-kong-country-pc/releases/tag/v0.1.0-beta.2) disponibiliza o executável e um ZIP com o mesmo aplicativo, guia e avisos. A lista de arquivos do ZIP é explícita. A pasta privada com ROM e dados de usuário fica fora dos anexos. A tradução só grava em memória as diferenças sobre a ROM verificada.

Os avisos de DKC1Recomp, snesrecomp e componentes de terceiros ficam incorporados ao executável por `cmake/ThirdPartyNotices.cmake`. Consulte `LICENCAS.txt` no ZIP ou use `DKC-PT-BR-Windows-x64.exe --licenses > LICENCAS.txt` pelo CMD. Uso não comercial. Os arquivos de código-fonte gerados localmente permanecem privados.

## Primeira prévia pública do código

A [v0.1.0-beta.1](https://github.com/rya3n/donkey-kong-country-pc/releases/tag/v0.1.0-beta.1) registra o port para Windows x64 com o piloto PT-BR. Os arquivos ZIP e tar.gz do GitHub contêm o repositório versionado. A compilação local requer as revisões indicadas em `config/upstream.lock.json` e uma cópia própria da ROM USA Rev 1. A distribuição do executável continua fora desta prévia.

## Publicação inicial

Em 2026-11-04 foi criado o repositório público [rya3n/donkey-kong-country-pc](https://github.com/rya3n/donkey-kong-country-pc). O conjunto inicial publicado contém README, CHANGELOG, os nove documentos em docs/ e .gitignore; sua visibilidade e os 12 arquivos foram conferidos pela API. O clone de referência permanece independente e não integra essa publicação.

Os links do Notion privado foram preservados apenas em .project-local.md, ignorado pelo Git. Os documentos técnicos públicos não dependem do acesso a essas páginas para serem compreendidos. Nenhuma versão jogável própria é anunciada nesta publicação.

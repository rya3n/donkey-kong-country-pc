# Visão e escopo

**Entrega aceita em 19/12/2026.** O port para Windows x64 em PT-BR foi concluído no escopo acordado. [Resultados e limites dos testes finais](05-VALIDACAO.md#aceite-final). Os requisitos iniciais abaixo foram definidos em 04/11/2026.

## Objetivo

Conseguir jogar Donkey Kong Country de SNES em um aplicativo nativo de Windows e construir uma base de trabalho que possamos compreender, modificar e reproduzir. A recompilação e a engenharia reversa são meios aceitos pelo usuário para chegar a esse resultado.

O caminho atual usa a ROM USA v1.1 (Rev 1) disponível, com configuração e integração próprias sobre o framework snesrecomp fixado. O usuário substituiu a espera pela v1.0 pelo pedido de começar com a ROM existente (D011). Os créditos e o histórico de terceiros permanecem identificados.

## Primeira entrega jogável proposta

| ID | Requisito | Evidência para aceitar |
| --- | --- | --- |
| R01 | Abrir o jogo no Windows com a ROM suportada | Registro de versão, hash e execução visível |
| R02 | Chegar do boot ao menu e à primeira fase | Roteiro repetível e captura da sessão |
| R03 | Mover, pular, rolar, trocar personagens e interagir | Verificação das ações na fase, com resultado esperado |
| R04 | Produzir imagem e áudio estáveis no trecho testado | Captura visível e observação de áudio identificadas |
| R05 | Salvar e recuperar progresso | Teste entre duas execuções e preservação de backup |
| R06 | Compilar localmente a revisão escolhida | Comandos completos, log e hash do executável resultante |
| R07 | Manter documentação reproduzível | Outra sessão consegue seguir o roteiro sem informações ocultas |

Estes são critérios para orientar a implementação. Já existe compilação e entrada automatizada na primeira fase, conforme o relatório Rev 1; a sessão interativa e os demais critérios permanecem pendentes. Passar a primeira fase também não seria validação do jogo completo.

## Escopo inicial

Windows x64, jogo original, ROM USA v1.1 (Rev 1), código e engine fixados em revisões identificáveis. O protótipo usa framebuffer de 256×224, sem widescreen; a proporção de apresentação em janela ainda será implementada e registrada. Resolução do framebuffer e proporção de exibição são parâmetros diferentes.

Controle por teclado é parte da verificação inicial. Controle físico será testado quando houver dispositivo disponível, sem presumir um modelo específico.

## Itens para uma etapa posterior

Suporte à ROM v1.2, mudanças de gameplay, widescreen próprio, aumento de taxa de simulação, arte HD, mods, outras plataformas e instalador. A presença desses recursos no projeto de terceiros não os torna entregas já validadas pelo nosso projeto.

## Forma de trabalhar

O usuário define objetivos e prioridades; o assistente prepara documentação, investigações e alterações dentro desse escopo. Não há prazo, equipe ampliada ou calendário de reuniões definido. As novas propostas permanecem explicitamente identificadas até serem adotadas.

A documentação e o primeiro protótipo reproduzível foram preparados. Os próximos passos são investigar a ampliação de cobertura e preparar a sessão interativa; as metas finais acordadas estão descritas a seguir.

## Meta final acordada — PT-BR e abertura direta

Após estabilizar e validar o port, a meta definida pelo usuário é traduzir o jogo para português brasileiro e entregá-lo com a experiência de um aplicativo comum de Windows: abrir o executável e jogar.

A ordem de trabalho é: port funcional, validação ampla, tradução e empacotamento final. A fase de tradução depende da aceitação da base estável. A expressão “funcionando perfeitamente” será acompanhada de evidências: campanha, transições, controles, áudio e persistência avaliados, sem defeitos críticos conhecidos nos cenários cobertos; não é uma garantia de ausência absoluta de bugs.

### Tradução

Inventariar textos e telas; definir glossário e tom em PT-BR; verificar fonte e acentos; traduzir os textos acessíveis ao jogador e revisar sua exibição no jogo. Confirmar o inventário antes de definir sua cobertura como completa. Tradução de textos em gráficos pode exigir trabalho separado. A técnica de localização ainda será escolhida após conhecer a base estável.

### Experiência de aplicativo

A abertura habitual deve iniciar o jogo sem terminal, comandos, compilação ou escolha repetida de ROM. Saves e preferências devem persistir, e os arquivos necessários devem acompanhar a instalação ou a versão portátil. O usuário não exigiu um único arquivo físico: o executável pode ter dados e bibliotecas de suporte, desde que a abertura continue simples.

A distribuição pública usa um executável portátil para Windows x64. Coloque a ROM própria USA Rev 1 com o nome indicado [nas instruções](../README.md#como-jogar) ao lado do executável para abrir diretamente. A pasta `data` mantém o progresso e as preferências.

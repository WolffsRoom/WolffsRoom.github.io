---
titulo: "[CANCELADO] HKV-3DS - Reconstruindo o port de Hollow Knight 3DS para PS Vita"
categoria: journal
subcategoria: news
grupo: Finalizado
data: "2026-11-25 22:54"
atualizado_em: "2026-12-30 21:17"
tag: "News · HKV-3DS · PS Vita"
status: "Cancelado"
resumo: "O projeto HKV-3DS foi cancelado devido às limitações da base de 3DS e à existência de abordagens mais promissoras para Hollow Knight no PS Vita."
chamada: "O HKV-3DS foi cancelado. Confira os motivos e as alternativas para uma versão definitiva de Hollow Knight no PS Vita."
capa: HK_3DS_CANCELED.png
capturas:
  - HK_3DS_CANCELED.png
ficha:
  Projeto: HKV-3DS para PS Vita
  Plataforma: PlayStation Vita
  Origem: Port de Hollow Knight para Nintendo 3DS
  Estado: Cancelado
fontes:
  Projeto base (silviognotti): https://github.com/silviognotti/HK3DS
---

Após uma análise mais aprofundada, decidi **cancelar o projeto HKV-3DS**, que tinha como objetivo reconstruir o port de Hollow Knight para Nintendo 3DS, originalmente desenvolvido por silviognotti, para o PlayStation Vita.

## O que foi desenvolvido

O projeto chegou à **v0.19 interna**, com uma compilação ARM nativa construída com VitaSDK. A implementação reaproveitou a engine em C do HK3DS e adaptou seus subsistemas ao Vita, sem depender da Unity nem de emulação do Nintendo 3DS.

- **Backend gráfico:** protótipo de compatibilidade com Citro2D/Citro3D, inicialmente via VitaGL e posteriormente com Vita2D/GXM. Foram implementados conversão de texturas PICA, batching de sprites, blending, cache de texturas e renderização em 960×544.
- **Interface e controles:** adaptação do menu, HUD, inventário, mapa, diário e controles para uma única tela, além de suporte a vídeos de abertura e recursos de localização. A interface ainda não reproduzia integralmente o comportamento da versão original.
- **Áudio:** mixer estéreo nativo via SceAudioOut, com 24 vozes lógicas, reamostragem, loops e streaming. Também foram desenvolvidos mecanismos de cache e conversão dos recursos de áudio.
- **Pipeline de conversão:** integração de 457 arquivos de salas e 921 ligações entre cenas; 29 ligações foram recuperadas e seis permaneceram sem resolução na auditoria. O processamento de recursos e a conversão eram feitos localmente, sem incluir os dados comerciais do jogo nos VPKs.
- **Testes:** builds internos foram executados no Vita3K e no PS Vita físico. Os logs da v0.11 confirmam a inicialização e transições entre quatro salas-piloto (Tutorial, Dirtmouth e Crossroads). A v0.19 foi compilada, mas a campanha completa e sua estabilidade não foram validadas.

## Problemas técnicos encontrados

- **Fidelidade gráfica:** texturas, camadas de cenário e objetos ausentes; problemas de parallax, iluminação e cores. A exportação dos shaders da Unity não fornecia suas implementações originais, exigindo aproximações e trabalho adicional.
- **Compatibilidade:** os primeiros testes com VitaGL apresentavam tela preta, e a v0.10 teve um crash de inicialização no Vita físico relacionado às relocações do executável. A correção foi incorporada à v0.11; nem todos os problemas de compatibilidade foram resolvidos.
- **Desempenho e memória:** atlas HD, caches e conversão de texturas pressionavam a memória e o tempo de renderização. Um trecho de Crossroads registrou cerca de 41 FPS no emulador na v0.17; isso não representa desempenho medido em hardware. A meta de 60 FPS não foi comprovada.
- **Conteúdo e comportamento:** apesar da expansão do pipeline de salas, ainda havia ligações de cenas não resolvidas, diferenças de interação, física e interface, além de validação pendente do áudio e de toda a progressão do jogo.

O trabalho demonstrou a viabilidade técnica de adaptar a engine em C ao Vita, mas também evidenciou que alcançar uma versão completa e fiel exigiria um esforço substancial de reconstrução.

## Motivos do cancelamento

- A base de 3DS é incompleta, com diversas partes do jogo ausentes e problemas gráficos, incluindo texturas e cenários com falhas visuais.
- O desenvolvimento e o suporte futuros da versão de 3DS são pouco prováveis.
- Considerando as alternativas disponíveis, os caminhos mais promissores para uma versão definitiva de Hollow Knight no PS Vita são continuar com o backport nativo, otimizando os scripts mais pesados; utilizar uma engine personalizada, como a Radical; ou desenvolver uma engine inteiramente em C, dedicada exclusivamente a Hollow Knight.

O cancelamento se refere **exclusivamente à abordagem baseada no port de Nintendo 3DS**.

Obrigado pelo interesse e pelo apoio de todos!

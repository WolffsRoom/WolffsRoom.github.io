---
titulo: "Hollow Knight: Silksong"
categoria: ports
grupo: Em andamento
data: "2027-01-02 02:55"
atualizado_em: "2027-01-02 02:55:00"
novidade: Release
versao: v0.26b
tag: "Port - Radical - PS Vita"
status: "Public Beta v0.26b"
resumo: "Vencedor da enquete da comunidade! A primeira beta pública (v0.26b) do port nativo de Hollow Knight: Silksong para PS Vita já está disponível."
chamada: "Capturada e levada a um reino desconhecido. Hollow Knight: Silksong chega em Public Beta ao PlayStation Vita!"
trofeus: true
notificacao_titleid: HSLK00001
icone_download: icon0.png
capa: capa.png
capturas:
  - captura-1.png
  - captura-2.png
  - captura-3.png
  - captura-4.png
  - captura-5.png
  - captura-6.png
  - captura-7.png
  - captura-8.png
ficha:
  Plataforma: PlayStation Vita
  Versão: "v0.26b (Public Beta)"
  Runtime: "Radical (xob0t)"
  Title ID: HSLK00001
  Idiomas: "10 idiomas oficiais (inclui PT-BR)"
  Troféus: "57 troféus nativos (NoTrpDrm)"
  Desenvolvimento: "Wolff's Room"
clock:
  CPU / GPU: "500 MHz / 222 MHz"
  CapUnlocker: "Opcional (4º núcleo e +16 MiB de RAM)"
links:
  Site oficial e Web Patcher: https://wolffsroom.store/SilksongVita/
  Baixar VPK (v0.26b): https://github.com/WolffsRoom/SilksongVita/releases/download/v0.26b/Silksong-Vita-v0.26-beta.vpk
  Patcher Offline (CLI .zip): https://github.com/WolffsRoom/SilksongVita/releases/download/v0.26b/SilksongVita-Patcher-CLI.zip
  Transferir progresso (PC / Vita / Switch): https://wolffsroom.store/SilksongVita/#save
fontes:
  GitHub do projeto: https://github.com/WolffsRoom/SilksongVita
  Radical (xob0t): https://github.com/xob0t/radical
  Jogo original (Steam): https://store.steampowered.com/app/1030300/
  Site oficial do jogo: https://hollowknightsilksong.com/
downloads:
  - tipo: vpk
    nome: "Hollow Knight: Silksong v0.26b (VPK)"
    repo: WolffsRoom/SilksongVita
    tag: v0.26b
    arquivo: Silksong-Vita-v0.26-beta.vpk
    versao: "0.26b"
    titleid: HSLK00001
    tamanho: 37397772
    precisa_dados: true
    instrucoes: https://wolffsroom.store/SilksongVita/#patcher
---

E aí, pessoal! Wolff aqui!

A comunidade votou e decidiu: a primeira **Public Beta (v0.26b)** do port não oficial de **Hollow Knight: Silksong** para **PlayStation Vita** já está disponível!

O port roda nativamente no console usando o runtime de código aberto **[Radical](https://github.com/xob0t/radical)**, feito por xob0t, sem streaming e sem emulação. Os arquivos do jogo são convertidos diretamente a partir da sua própria cópia da Steam para o formato do PS Vita.

## Destaques

- Execução nativa no PS Vita em até 960 × 544, com resolução dinâmica de 6 níveis (de 640 × 448 a 960 × 544) ou presets fixos nas opções de vídeo.
- Controles adaptados ao PS Vita com ícones dos botões, painel frontal e traseiro para Arpão e Dash/Corrida (trocáveis com L e R nas opções) e remapeamento completo.
- 57 troféus nativos com nomes, descrições e ícones oficiais em inglês e português brasileiro (com o plugin NoTrpDrm).
- Cutscenes em H.264 decodificadas por hardware, trilha sonora original, vozes e efeitos sonoros.
- Todos os 10 idiomas oficiais da versão de PC, incluindo português brasileiro.
- Suporte opcional ao plugin CapUnlocker (4º núcleo da CPU e +16 MiB de memória).
- Conversor de saves entre **PC (Steam)**, **PS Vita** e **Nintendo Switch (JKSV)** direto no [site do projeto](https://wolffsroom.store/SilksongVita/#save).

## Public Beta

Esta ainda é uma versão beta. Bugs e problemas ainda não identificados podem ocorrer em sessões longas. Salve seu progresso nos bancos com frequência e mantenha uma cópia de segurança dos seus saves em `ux0:data/HWSilksong_saves/default/`.

## Instalação

Você precisa da sua própria cópia de Hollow Knight: Silksong na Steam (Windows), um PS Vita ou PS TV desbloqueado com VitaShell e cerca de **2,3 GB livres** no cartão de memória.

- Abra o [site oficial do port](https://wolffsroom.store/SilksongVita/#patcher) no Chrome ou Edge, selecione a pasta da Steam e gere a pasta `HWSilksong`.
- Se tiver qualquer problema com o patcher no navegador, baixe o **Patcher Offline (CLI .zip)** acima, extraia e arraste a pasta do jogo sobre `SilksongVita-Patcher.bat` (requer Node.js 18+; FFmpeg opcional para as cutscenes).
- Copie a pasta `HWSilksong` para `ux0:data/` no PS Vita via VitaShell.
- Instale `Silksong-Vita-v0.26-beta.vpk` pelo VitaShell ou diretamente pelo app **Wolff's Store**.
- Abra pela LiveArea e aguarde o registro dos troféus na primeira inicialização.

## Relatar problemas

Se encontrar travamentos ou bugs, abra uma issue no [GitHub do projeto](https://github.com/WolffsRoom/SilksongVita/issues) informando a versão, o local e enviando os arquivos `radical.log` ou `stall.txt` de `ux0:data/HWSilksong/` (você pode ativar os Logs de Desenvolvedor em Opções > Vídeo > Avançado).

## Créditos

Jogo original desenvolvido e publicado pela Team Cherry. Port para PS Vita por Wolff's Room, usando [Radical](https://github.com/xob0t/radical) por xob0t e [dn2cpp](https://github.com/takuma-komatsu/dn2cpp) por Takuma Komatsu. Agradecimentos a GrapheneCt (CapUnlocker), Rinnegatamante (NoTrpDrm), [bloodorca](https://bloodorca.github.io/hollow/) (formato de saves do Switch) e à comunidade homebrew do PS Vita.

Projeto de fã sem fins comerciais. Apoie os criadores adquirindo o jogo original na [Steam](https://store.steampowered.com/app/1030300/).

Forte abraço, pessoal!

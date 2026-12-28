---
titulo: "Pizza Tower: Peppino's Xmas Break Plus"
categoria: ports
grupo: Finalizado
data: "2026-12-27 22:13"
novidade: Release
tag: "Port · GameMaker · PS Vita"
status: "v0.19 · Jogável"
versao: v0.19
resumo: "Peppino, The Noise e Snick chegam ao PS Vita em uma coletânea natalina de fases clássicas de Pizza Tower, com execução nativa e otimizações para o portátil."
chamada: "É Natal na Pizza Tower! Explore a Xmas Tower e revisite fases clássicas com Peppino, The Noise e Snick no PlayStation Vita."
notificacao_titleid: PTXMASPL1
icone_download: icon0.png
capa: capa.png
pixelado: true
capturas:
  - captura-1.png
  - captura-2.png
  - captura-3.png
  - captura-4.png
  - captura-5.png
  - captura-6.png
  - captura-7.png
  - captura-8.png
  - captura-9.png
  - captura-10.png
  - captura-11.png
ficha:
  Plataforma: PlayStation Vita
  Versão: "v0.19"
  Engine: GameMaker Studio 2
  Runtime: Butterscotch + VitaGL + OpenAL
  Title ID: PTXMASPL1
  Dados: ux0:data/ptxmas/
links:
  Baixar VPK: https://github.com/WolffsRoom/PizzaTowerXmasBreakVita/releases/download/v0.18/PizzaTowerXmasPlus-v0.19.vpk
  Baixar dados: https://github.com/WolffsRoom/PizzaTowerXmasBreakVita/releases/download/v0.18/ptxmas.zip
fontes:
  GitHub: https://github.com/WolffsRoom/PizzaTowerXmasBreakVita
  Mod original (itch.io): https://angrybirdcooler.itch.io/pizza-tower-peppinos-xmas-break-plus
downloads:
  - tipo: vpk
    nome: "Pizza Tower: Peppino's Xmas Break Plus (VPK)"
    repo: WolffsRoom/PizzaTowerXmasBreakVita
    tag: v0.18
    arquivo: PizzaTowerXmasPlus-v0.19.vpk
    versao: "0.19"
    titleid: PTXMASPL1
    tamanho: 1946991
    precisa_dados: true
    instrucoes: https://github.com/WolffsRoom/PizzaTowerXmasBreakVita#installation-guide
  - tipo: dados
    nome: "Pizza Tower: Peppino's Xmas Break Plus (Data)"
    repo: WolffsRoom/PizzaTowerXmasBreakVita
    tag: v0.18
    arquivo: ptxmas.zip
    versao: "0.19"
    tamanho: 82843911
    pasta_dados: ptxmas
    sha256: "5747eb5bf674e951cb125e10bf8c42facab6ae77204c44e8280a2036e765bbf3"
    instrucoes: https://github.com/WolffsRoom/PizzaTowerXmasBreakVita#installation-guide
---

E aí, pessoal! Wolff aqui!

**Pizza Tower: Peppino's Xmas Break Plus** acaba de chegar ao **PlayStation Vita**! A primeira versão pública (v0.19) deste port não oficial do mod gratuito de AngryBirdCooler já está disponível.

Explore a Xmas Tower com **Peppino, The Noise e Snick** e revisite fases de cinco versões clássicas de Pizza Tower, incluindo SAGE 2019, Noise's Hardoween, Strongcold, Golf e Grinch Race.

## Destaques

- Controles nativos do PS Vita com ícones dos botões PlayStation.
- Runtime Butterscotch personalizado com renderização acelerada via VitaGL.
- Texturas BC3 e RGBA4444 pré-processadas e empacotadas para reduzir o carregamento e o uso de memória.
- Streaming de músicas em OGG via OpenAL, com processamento em um núcleo dedicado.
- Tela de carregamento natalina, LiveArea personalizada e correções de shaders.
- Log de depuração desativado por padrão (ativável com **Select** no menu Options).

## Instalação

Instale o VPK e baixe os dados diretamente pela **Wolff's Store** no PS Vita. A instalação dos dados destina-se a `ux0:data/ptxmas/`. Se baixar manualmente pelo site, extraia `ptxmas.zip` em `ux0:data/` (o ZIP já inclui a pasta `ptxmas`). Os dois arquivos devem ficar diretamente em `ux0:data/ptxmas/`: `ptxmas_data.pak` e `ptxmas_tex.pak`. Não crie uma segunda pasta `ptxmas` dentro dela.

Se preferir gerar os dados manualmente no PC a partir da [página oficial do mod no itch.io](https://angrybirdcooler.itch.io/pizza-tower-peppinos-xmas-break-plus), o patcher arrastar-e-soltar (`PizzaTowerXmasPlus-Patcher.zip`) também está disponível nas [instruções do GitHub](https://github.com/WolffsRoom/PizzaTowerXmasBreakVita#installation-guide).

## Requisitos

- PS Vita desbloqueado (HENkaku/Ensō).
- Plugins kubridge e FdFix (ou equivalente compatível) e libshacccg.suprx.

## Créditos

Tour De Pizza pelo jogo original, AngryBirdCooler pelo mod Peppino's Xmas Break Plus, os demais colaboradores do mod, Butterscotch e seus contribuidores, Rinnegatamante pelo VitaGL e Wolff's Room pelo port não oficial para PS Vita.

Forte abraço, pessoal, e boas festas!
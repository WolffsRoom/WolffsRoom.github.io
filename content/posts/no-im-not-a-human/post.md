---
titulo: No, I'm not a Human (closed beta)
categoria: ports
grupo: Em andamento
data: 2026-12-14 00:09
tag: Port · Unity · PS Vita
status: Beta fechada
resumo: A v0.33-beta traz respostas maiores nos diálogos e ajustes nos visitantes e nas animações das mãos. Quem já tem os dados da v0.20 só precisa atualizar o VPK.
chamada: Quem bate à sua porta durante a noite? No, I’m not a Human está em desenvolvimento
  para PS Vita.
notificacao_titleid: NHVT00001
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
destaque_home: false
ficha:
  Plataforma: PlayStation Vita
  Engine: Unity 2018.2.19f1 / IL2CPP (PSP2)
  Versão: v0.33-beta
  Title ID: NHVT00001
  Desenvolvimento: Wolff's Room
  Status: Beta fechada · Key e Wi-Fi obrigatórios
links:
  Baixar VPK: https://downloads.wolffsroom.store/v1/download/nothuman/0.33-beta/NoNotHuman-Vita-Beta.vpk
  Baixar dados: https://downloads.wolffsroom.store/v1/download/nothuman/0.20/NotHuman_Data.zip
fontes:
  GitHub do projeto: https://github.com/WolffsRoom/NotHumanVita
  Jogo original (Steam): https://store.steampowered.com/app/3180070/No_Im_not_a_Human/
---

E aí, pessoal! Wolff aqui! A **v0.33-beta de No, I'm not a Human** já está disponível para testes no PS Vita.

**Beta fechada.** Qualquer pessoa pode baixar os arquivos. Para jogar, é preciso ser um testador autorizado, ter uma Key válida da Wolff's Store e estar conectado ao Wi-Fi.

## Atualização da v0.20 até v0.32

**Escolha apenas Baixar VPK.** Mantenha a pasta `ux0:data/NotHuman` e seus saves. O pacote de dados de 558 MB continua o mesmo. Recomendo **1,5 GiB livres** para a instalação e os arquivos temporários. Na primeira abertura, o jogo reconstrói alguns arquivos. Isso pode levar alguns minutos. Mantenha o jogo aberto até terminar. Nas próximas vezes, ele reutiliza os arquivos atualizados.

## Novidades da v0.33-beta

- **Respostas nos diálogos.** Aumentei os botões e o espaço para a quebra de linha. O texto se ajusta quando há várias respostas na tela.
- **Visitantes na porta.** Cada personagem mantém a escala ao mudar de expressão. Suavizei a distorção perto da borda inferior para evitar o corte na base do corpo.
- **Batidas na porta.** Cada visitante bate ao chegar, mesmo se você tiver atendido o anterior rapidamente. As repetições mantêm os intervalos originais.
- **Memória em partidas longas.** As animações das mãos agora carregam quando você usa um objeto. A mudança libera memória para os diálogos na porta. Se chegar à noite 17, conte se conseguiu conversar com o Profeta.
- **Animações das mãos.** Reorganizei os quadros para preservar mais detalhes ao tirar foto, se limpar, segurar o gato e entregar o bilhete. Ajustei também o tamanho e a posição das bebidas e da arma.

Esta versão inclui os ícones e as descrições dos troféus da v0.32. Se alguma resposta aparecer cortada ou um visitante ainda parecer flutuar, me diga em qual conversa isso aconteceu.

O artbook de 26 páginas continua no manual da LiveArea. Os troféus experimentais dependem do NoTrpDrm.

## Primeira instalação

Na **Wolff's Store v1.3.33 ou mais recente**, abra este post e escolha **Instalar / Atualizar jogo**. Mantenha a loja aberta até terminar. Ela prepara os dados antes de instalar o VPK.

Para instalar manualmente, extraia `NotHuman_Data.zip` em `ux0:data` e confira se a pasta `ux0:data/NotHuman/Media` existe. Depois instale `No, I'm not a Human.vpk`. Os dados extraídos ocupam cerca de 1,42 GiB. Reserve espaço extra para o ZIP e a instalação.

[Baixe a versão mais recente da Wolff's Store](https://github.com/WolffsRoom/WolffsStore/releases/latest).

## Testes no PS Vita

Se o jogo travar, me conte em qual cômodo você estava e o que fez logo antes. Se notar um problema de animação, indique o personagem e a cena. Antes de abrir o jogo de novo, copie `ux0:data/NotHuman/bootstrap.log` e `ux0:data/NHVT00001/player-diagnostic.log`. Nunca envie a Key ou o arquivo `beta-credential`.

## Sobre o port

O projeto utiliza Unity 2018.2.19f1 e IL2CPP para PSP2. Os controles, a interface e a renderização foram adaptados à tela de 960 × 544 do Vita, com suporte aos dois analógicos e à tela de toque.

## Estado atual

Os testes no hardware real continuam, com foco em desempenho, estabilidade e validação da campanha e dos finais. As imagens mostram o progresso atual do projeto. A última captura contém spoiler.

**Os arquivos de teste estão disponíveis para download. O acesso ao jogo continua restrito à Beta fechada, sem previsão de lançamento aberto.**

## Créditos

- Jogo original: Trioskaz, publicado por CRITICAL REFLEX.
- Port para PS Vita: Wolff's Room.
- Agradecimentos a [xob0t](https://github.com/xob0t).

Acompanhe o desenvolvimento pelo GitHub do projeto e apoie os desenvolvedores do [jogo original na Steam](https://store.steampowered.com/app/3180070/No_Im_not_a_Human/).

Até logo, pessoal!

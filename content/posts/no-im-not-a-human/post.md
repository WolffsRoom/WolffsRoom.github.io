---
titulo: No, I'm not a Human (closed beta)
categoria: ports
grupo: Em andamento
data: 2026-12-14 00:09
tag: Port · Unity · PS Vita
status: Beta fechada
resumo: VPK de testes atualizado para v0.26-beta. Os dados continuam compatíveis; quem já os instalou precisa baixar apenas o VPK. Acesso ao jogo restrito ao beta fechado.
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
  Versão: v0.26-beta
  Title ID: NHVT00001
  Desenvolvimento: Wolff's Room
  Status: Beta fechada · Key e Wi-Fi obrigatórios
links:
  Baixar VPK: https://downloads.wolffsroom.store/v1/download/nothuman/0.26-beta/NoNotHuman-Vita-Beta.vpk
  Baixar dados: https://downloads.wolffsroom.store/v1/download/nothuman/0.20/NotHuman_Data.zip
fontes:
  GitHub do projeto: https://github.com/WolffsRoom/NotHumanVita
  Jogo original (Steam): https://store.steampowered.com/app/3180070/No_Im_not_a_Human/
---

E aí, pessoal! Wolff aqui! A **v0.26-beta de No, I'm not a Human** já está disponível para testes no PS Vita.

**Beta fechada.** Qualquer pessoa pode baixar os arquivos. Para jogar, é preciso ser um testador autorizado, ter uma Key válida da Wolff's Store e estar conectado ao Wi-Fi.

## Atualização da v0.20 até v0.25

**Escolha apenas Baixar VPK.** Mantenha a pasta `ux0:data/NotHuman` e seus saves. O pacote de dados de 558 MB continua o mesmo. Recomendo **1,5 GiB livres** para a instalação e os arquivos temporários. Na primeira abertura, deixe o jogo concluir a verificação dos dados.

## Compilação de testes v0.26-beta

Este é o VPK mais recente validado para distribuição aos testadores. As verificações do pacote e da compatibilidade dos dados passaram; os testes de estabilidade no Vita continuam. Não é necessário baixar os dados novamente.

## Melhorias incluídas desde a v0.23-beta

- **Invasão do Visitante.** Corrigi as coordenadas da câmera e o movimento da porta e do Visitante no final em que você está sozinho. O escurecimento deve acontecer só no fim da animação.
- **Vídeo final.** Ajustei a seleção das faixas de áudio e vídeo no Vita. Se o MP4 não iniciar, a versão de reserva agora roda em 512 × 256 a 18 FPS.
- **Desempenho e diagnóstico.** Reduzi as verificações de interface durante a cena e agrupei as gravações no log. O jogo agora registra a posição da câmera e os erros do reprodutor.

## Primeira instalação

Na **Wolff's Store v1.3.33 ou mais recente**, abra este post e escolha **Instalar / Atualizar jogo**. Mantenha a loja aberta até terminar. Ela prepara os dados antes de instalar o VPK.

Para instalar manualmente, extraia `NotHuman_Data.zip` em `ux0:data` e confira se a pasta `ux0:data/NotHuman/Media` existe. Depois instale `No, I'm not a Human.vpk`. Os dados extraídos ocupam cerca de 1,42 GB. Reserve espaço extra para o ZIP e a instalação.

[Baixe a versão mais recente da Wolff's Store](https://github.com/WolffsRoom/WolffsStore/releases/latest).

## Testes no PS Vita

Se a invasão ainda ficar com a tela preta ou o vídeo apresentar artefatos, me conte se o áudio continuou e em que momento a imagem falhou. Antes de abrir o jogo de novo, copie `ux0:data/NotHuman/bootstrap.log` e `ux0:data/NHVT00001/player-diagnostic.log`. Nunca envie a Key ou o arquivo `beta-credential`.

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

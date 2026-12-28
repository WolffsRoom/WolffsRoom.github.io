---
titulo: No, I'm not a Human (closed beta)
categoria: ports
grupo: Em andamento
data: 2026-12-14 00:09
tag: Port · Unity · PS Vita
status: Beta fechada
resumo: A v0.31-beta libera memória ao dormir e traz ajustes no olho mágico e nas legendas. Quem já tem os dados da v0.20 só precisa atualizar o VPK.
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
  Versão: v0.31-beta
  Title ID: NHVT00001
  Desenvolvimento: Wolff's Room
  Status: Beta fechada · Key e Wi-Fi obrigatórios
links:
  Baixar VPK: https://downloads.wolffsroom.store/v1/download/nothuman/0.31-beta/NoNotHuman-Vita-Beta.vpk
  Baixar dados: https://downloads.wolffsroom.store/v1/download/nothuman/0.20/NotHuman_Data.zip
fontes:
  GitHub do projeto: https://github.com/WolffsRoom/NotHumanVita
  Jogo original (Steam): https://store.steampowered.com/app/3180070/No_Im_not_a_Human/
---

E aí, pessoal! Wolff aqui! A **v0.31-beta de No, I'm not a Human** já está disponível para testes no PS Vita.

**Beta fechada.** Qualquer pessoa pode baixar os arquivos. Para jogar, é preciso ser um testador autorizado, ter uma Key válida da Wolff's Store e estar conectado ao Wi-Fi.

## Atualização da v0.20 até v0.30

**Escolha apenas Baixar VPK.** Mantenha a pasta `ux0:data/NotHuman` e seus saves. O pacote de dados de 558 MB continua o mesmo. Recomendo **1,5 GiB livres** para a instalação e os arquivos temporários. Na primeira abertura, o jogo reconstrói alguns arquivos. Isso pode levar alguns minutos. Mantenha o jogo aberto até terminar. Nas próximas vezes, ele reutiliza os arquivos atualizados.

## Novidades da v0.31-beta

- **TV e memória.** Ao dormir, o jogo libera retratos sem uso e imagens de reportagens anteriores. Isso deve reduzir os travamentos em partidas longas. Se chegar ao dia 8, me conte se conseguiu assistir ao noticiário até o fim e continuar jogando no Vita.
- **Legendas.** Reduzi em 30% o texto das janelas. Os comentários ao interagir com objetos agora usam o mesmo tamanho.
- **Olho mágico.** A imagem se curva ao aproximar o rosto da porta. O visitante e a caixa de diálogo acompanham o efeito da lente.
- **Iluminação noturna.** Ao acordar à noite, o quarto já deve aparecer esverdeado durante a abertura dos olhos.
- **Controles.** O ícone de Sair agora tem o mesmo tamanho dos ícones de Ouvir e Responder.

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

---
titulo: No, I'm not a Human (closed beta)
tag: Port · Unity · PS Vita
status: Closed beta
resumo: v0.33-beta brings larger dialogue choices, steadier visitor portraits and sharper hand animations. If you have v0.20 data, update only the VPK.
chamada: Who is knocking at your door at night? No, I’m not a Human is in development
  for PS Vita.
ficha:
  Platform: PlayStation Vita
  Engine: Unity 2018.2.19f1 / IL2CPP (PSP2)
  Version: v0.33-beta
  Title ID: NHVT00001
  Development: Wolff's Room
  Status: Closed beta · Key and Wi-Fi required
links:
  Download VPK: https://downloads.wolffsroom.store/v1/download/nothuman/0.33-beta/NoNotHuman-Vita-Beta.vpk
  Download data: https://downloads.wolffsroom.store/v1/download/nothuman/0.20/NotHuman_Data.zip
fontes:
  Project GitHub: https://github.com/WolffsRoom/NotHumanVita
  Original game (Steam): https://store.steampowered.com/app/3180070/No_Im_not_a_Human/
---

Hey everyone, Wolff here! **No, I'm not a Human v0.33-beta** is ready for testing on PS Vita.

**Closed beta.** Anyone can download the files. Only authorized testers with a valid Wolff's Store Key and Wi-Fi can play.

## Updating from v0.20 through v0.32

**Choose Download VPK only.** Keep `ux0:data/NotHuman` and your saves. You can skip the unchanged 558 MB data archive. I recommend **1.5 GiB free** for installation and temporary files. The first launch rebuilds some game files and can take several minutes. Keep the game open until it finishes. Later launches reuse the updated files.

## What's new in v0.33-beta

- **Dialogue choices.** Larger buttons give longer replies more room to wrap. The text adjusts to fit when several choices appear at once.
- **Visitors at the door.** Portraits keep their scale as expressions change. The lens effect fades near the bottom so it no longer cuts through the visitor's body.
- **Door knocks.** Each new visitor now knocks on arrival, even if you answered the previous visitor quickly. Repeat knocks keep their original timing.
- **Memory during long runs.** Hand animations now load when you use an item, leaving more memory for conversations at the door. If you reach night 17, let me know whether you can speak with the Prophet.
- **Hand animations.** I repacked the frames to keep more detail when you take a picture, wash up, hold the cat or hand over a note. The camera, drinks and shotgun now follow their original frame positions more closely.

The updated trophy art and descriptions from v0.32 are included. When testing, please report any cut-off replies or visitors that still seem to float above the bottom of the screen.

The 26-page artbook is still in the LiveArea manual. The experimental trophy set requires NoTrpDrm.

## First installation

In **Wolff's Store v1.3.33 or newer**, open this post and select **Install / Update game**. Keep the Store open until installation finishes. It prepares the game data before installing the VPK.

For a manual installation, extract `NotHuman_Data.zip` into `ux0:data` so that `ux0:data/NotHuman/Media` exists. Then install `No, I'm not a Human.vpk`. The extracted data takes about 1.42 GiB. Allow extra space for the archive and installation.

[Get the latest Wolff's Store release](https://github.com/WolffsRoom/WolffsStore/releases/latest).

## Testing on PS Vita

If the game stalls, tell me which room you were in and what you were doing just before it happened. For animation issues, include the character and scene. Before reopening the game, copy `ux0:data/NotHuman/bootstrap.log` and `ux0:data/NHVT00001/player-diagnostic.log`. Keep your Key and `beta-credential` private.

## About the port

The project uses Unity 2018.2.19f1 and IL2CPP for PSP2. Controls, interface and rendering have been adapted to the Vita's 960 × 544 display, including dual analog sticks and touchscreen support.

## Current status

Testing on real hardware continues, focusing on performance, stability, and validation of the campaign and endings. The screenshots show the project's current progress. The last screenshot contains a spoiler.

**Test files are available to download. Playing remains restricted to the closed beta, with no announced open release date.**

## Credits

- Original game: Trioskaz, published by CRITICAL REFLEX.
- PS Vita port: Wolff's Room.
- Acknowledgements to [xob0t](https://github.com/xob0t).

Follow development on the project's GitHub and support the developers through the [original game on Steam](https://store.steampowered.com/app/3180070/No_Im_not_a_Human/).

See you soon!

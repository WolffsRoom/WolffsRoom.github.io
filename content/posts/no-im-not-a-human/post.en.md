---
titulo: No, I'm not a Human (closed beta)
tag: Port · Unity · PS Vita
status: Closed beta
resumo: v0.27-beta adds optional rear touch controls, larger window dialogue and changes to 3D scenes and ending videos. If you have the v0.20 data, you only need the VPK.
chamada: Who is knocking at your door at night? No, I’m not a Human is in development
  for PS Vita.
ficha:
  Platform: PlayStation Vita
  Engine: Unity 2018.2.19f1 / IL2CPP (PSP2)
  Version: v0.27-beta
  Title ID: NHVT00001
  Development: Wolff's Room
  Status: Closed beta · Key and Wi-Fi required
links:
  Download VPK: https://downloads.wolffsroom.store/v1/download/nothuman/0.27-beta/NoNotHuman-Vita-Beta.vpk
  Download data: https://downloads.wolffsroom.store/v1/download/nothuman/0.20/NotHuman_Data.zip
fontes:
  Project GitHub: https://github.com/WolffsRoom/NotHumanVita
  Original game (Steam): https://store.steampowered.com/app/3180070/No_Im_not_a_Human/
---

Hey everyone, Wolff here! **No, I'm not a Human v0.27-beta** is ready for testing on PS Vita.

**Closed beta.** Anyone can download the files. Only authorized testers with a valid Wolff's Store Key and Wi-Fi can play.

## Updating from v0.20 through v0.26

**Choose Download VPK only.** Keep `ux0:data/NotHuman` and your saves. You can skip the unchanged 558 MB data archive. I recommend **1.5 GiB free** for installation and temporary files. On first launch, keep the game open until it finishes checking the data.

## What's new in v0.27-beta

- **Optional rear touchpad.** Turn on Rear touchpad in Settings. Touch the back of the Vita to show the cursor, slide your finger to aim, then lift to click at the last position shown.
- **Independent touch controls.** Touch settings replace resolution and fullscreen. The touchscreen starts on and the rear touchpad starts off. The game saves your choices. Turn both off to play with buttons and sticks alone.
- **Window dialogue.** The box and text are 30% larger for easier reading on the Vita screen.
- **3D scenes.** I reduced repeated stick reads and interaction checks while the camera is still, and spread interface checks across frames.
- **Endings.** I re-encoded all 11 ending videos and adjusted the visible area to reduce artifacts around the edges.

## First installation

In **Wolff's Store v1.3.33 or newer**, open this post and select **Install / Update game**. Keep the Store open until installation finishes. It prepares the game data before installing the VPK.

For a manual installation, extract `NotHuman_Data.zip` into `ux0:data` so that `ux0:data/NotHuman/Media` exists. Then install `No, I'm not a Human.vpk`. The extracted data takes about 1.42 GiB. Allow extra space for the archive and installation.

[Get the latest Wolff's Store release](https://github.com/WolffsRoom/WolffsStore/releases/latest).

## Testing on PS Vita

If a click misses the target, tell me which object and room you were in. If you see video artifacts, please include the ending and the time they appear. Before reopening the game, copy `ux0:data/NotHuman/bootstrap.log` and `ux0:data/NHVT00001/player-diagnostic.log`. Keep your Key and `beta-credential` private.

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

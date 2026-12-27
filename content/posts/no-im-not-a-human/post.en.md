---
titulo: No, I'm not a Human (closed beta)
tag: Port · Unity · PS Vita
status: Closed beta
resumo: Test VPK updated to v0.26-beta. Existing data remains compatible; returning testers only need the VPK. Playing remains restricted to the closed beta.
chamada: Who is knocking at your door at night? No, I’m not a Human is in development
  for PS Vita.
ficha:
  Platform: PlayStation Vita
  Engine: Unity 2018.2.19f1 / IL2CPP (PSP2)
  Version: v0.26-beta
  Title ID: NHVT00001
  Development: Wolff's Room
  Status: Closed beta · Key and Wi-Fi required
links:
  Download VPK: https://downloads.wolffsroom.store/v1/download/nothuman/0.26-beta/NoNotHuman-Vita-Beta.vpk
  Download data: https://downloads.wolffsroom.store/v1/download/nothuman/0.20/NotHuman_Data.zip
fontes:
  Project GitHub: https://github.com/WolffsRoom/NotHumanVita
  Original game (Steam): https://store.steampowered.com/app/3180070/No_Im_not_a_Human/
---

Hey everyone, Wolff here! **No, I'm not a Human v0.26-beta** is ready for testing on PS Vita.

**Closed beta.** Anyone can download the files. Only authorized testers with a valid Wolff's Store Key and Wi-Fi can play.

## Updating from v0.20 through v0.25

**Choose Download VPK only.** Keep `ux0:data/NotHuman` and your saves. You can skip the unchanged 558 MB data archive. I recommend **1.5 GiB free** for installation and temporary files. On first launch, keep the game open until it finishes checking the data.

## Test build v0.26-beta

This is the latest VPK validated for distribution to testers. Package and data compatibility checks passed; Vita stability testing continues. Existing testers do not need to download the data again.

## Improvements included since v0.23-beta

- **Home invasion.** I corrected the camera coordinates and the movement of the door and the Visitor in the ending where you're home alone. The screen should fade to black only at the end of the animation.
- **Ending video.** I changed how the Vita selects the audio and video tracks. If the MP4 fails to start, the backup video now plays at 512 × 256 and 18 FPS.
- **Performance and diagnostics.** The game checks the interface less often during this scene and groups log writes. The log now records camera positions and video playback errors.

## First installation

In **Wolff's Store v1.3.33 or newer**, open this post and select **Install / Update game**. Keep the Store open until installation finishes. It prepares the game data before installing the VPK.

For a manual installation, extract `NotHuman_Data.zip` into `ux0:data` so that `ux0:data/NotHuman/Media` exists. Then install `No, I'm not a Human.vpk`. The extracted data takes about 1.42 GB. Allow extra space for the archive and installation.

[Get the latest Wolff's Store release](https://github.com/WolffsRoom/WolffsStore/releases/latest).

## Testing on PS Vita

If the screen stays black during the invasion or the video shows artifacts, please mention when the image failed and whether you could still hear the audio. Before reopening the game, copy `ux0:data/NotHuman/bootstrap.log` and `ux0:data/NHVT00001/player-diagnostic.log`. Keep your Key and `beta-credential` private.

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

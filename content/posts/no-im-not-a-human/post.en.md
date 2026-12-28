---
titulo: No, I'm not a Human (closed beta)
tag: Port · Unity · PS Vita
status: Closed beta
resumo: v0.30-beta adds experimental Vita trophies and a 26-page artbook. If you already have the v0.20 data, update only the VPK.
chamada: Who is knocking at your door at night? No, I’m not a Human is in development
  for PS Vita.
ficha:
  Platform: PlayStation Vita
  Engine: Unity 2018.2.19f1 / IL2CPP (PSP2)
  Version: v0.30-beta
  Title ID: NHVT00001
  Development: Wolff's Room
  Status: Closed beta · Key and Wi-Fi required
links:
  Download VPK: https://downloads.wolffsroom.store/v1/download/nothuman/0.30-beta/NoNotHuman-Vita-Beta.vpk
  Download data: https://downloads.wolffsroom.store/v1/download/nothuman/0.20/NotHuman_Data.zip
fontes:
  Project GitHub: https://github.com/WolffsRoom/NotHumanVita
  Original game (Steam): https://store.steampowered.com/app/3180070/No_Im_not_a_Human/
---

Hey everyone, Wolff here! **No, I'm not a Human v0.30-beta** is ready for testing on PS Vita.

**Closed beta.** Anyone can download the files. Only authorized testers with a valid Wolff's Store Key and Wi-Fi can play.

## Updating from v0.20 through v0.29

**Choose Download VPK only.** Keep `ux0:data/NotHuman` and your saves. You can skip the unchanged 558 MB data archive. I recommend **1.5 GiB free** for installation and temporary files. The first launch rebuilds some game files and can take several minutes. Keep the game open until it finishes. Later launches reuse the updated files.

## What's new in v0.30-beta

- **Vita trophies in testing.** I mapped 60 achievements from the PC build used for this port and added a platinum trophy. The trophy feature needs NoTrpDrm. Please let me know whether the set registers on your Vita and whether you see a notification after your first inspection.
- **Artbook.** Open the manual in LiveArea to browse all 26 pages. You can zoom in to read the captions. Watch out for spoilers!
- **Windows and TV.** The blinds become slightly transparent when open. Window captions are larger, night scenes are brighter, and I adjusted the TV picture to cover the whole screen inside the bezel.
- **Controls.** I adjusted the focus and navigation in Settings, standardized the action icons and added a prompt to press X to skip. With the rear touchpad enabled, move the cursor over the cat to hear it meow. Lift your finger to interact.
- **Other fixes.** I adjusted the Prophetic Man's portrait, added a flash and fade to black when firing, and changed the main menu's Exit action to close the app.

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

---
titulo: "Hollow Knight: Silksong"
tag: "Port - Radical - PS Vita"
status: "v0.26b Public Beta"
resumo: "Community poll winner! The first public beta (v0.26b) of the native Hollow Knight: Silksong port for PS Vita is now available."
chamada: "Captured and taken to a distant land. Hollow Knight: Silksong arrives in Public Beta on PlayStation Vita!"
ficha:
  Platform: PlayStation Vita
  Version: "v0.26b (Public Beta)"
  Runtime: "Radical (xob0t)"
  Title ID: HSLK00001
  Languages: "All 10 official languages"
  Trophies: "57 native trophies (NoTrpDrm)"
  Development: "Wolff's Room"
clock:
  CPU / GPU: "500 MHz / 222 MHz"
  CapUnlocker: "Optional (4th CPU core and +16 MiB RAM)"
links:
  Official Website and Web Patcher: https://wolffsroom.store/SilksongVita/
  Download VPK (v0.26b): https://github.com/WolffsRoom/SilksongVita/releases/download/v0.26b/Silksong-Vita-v0.26-beta.vpk
  Offline Patcher (CLI .zip): https://github.com/WolffsRoom/SilksongVita/releases/download/v0.26b/SilksongVita-Patcher-CLI.zip
  Transfer Progress (PC / Vita / Switch): https://wolffsroom.store/SilksongVita/#save
fontes:
  Project GitHub: https://github.com/WolffsRoom/SilksongVita
  Radical (xob0t): https://github.com/xob0t/radical
  Original game (Steam): https://store.steampowered.com/app/1030300/
  Official game site: https://hollowknightsilksong.com/
---

Hey everyone, Wolff here!

The community voted and the winner is here: the first **Public Beta (v0.26b)** of the unofficial **Hollow Knight: Silksong** port for **PlayStation Vita** is now available!

The port runs natively on the handheld using **[Radical](https://github.com/xob0t/radical)**, an open-source runtime for Unity games by xob0t, without streaming or emulation. Your game files are converted locally from your own Steam copy into the PS Vita format.

## Highlights

- Native PS Vita rendering at up to 960 × 544, with 6-step dynamic resolution (640 × 448 to 960 × 544) or fixed resolution presets in Video options.
- PlayStation Vita button prompts, front and rear touch panels for Harpoon and Dash/Sprint (swappable with L and R in options), and full button remapping.
- 57 native trophies with official names, descriptions and icons in English and Brazilian Portuguese (requires NoTrpDrm).
- Hardware-decoded H.264 cutscenes, original soundtrack, voices and sound effects.
- All 10 official PC languages included.
- Optional CapUnlocker support (fourth CPU core and 16 MiB of extra memory).
- Save transfer and conversion between **PC (Steam)**, **PS Vita** and **Nintendo Switch (JKSV)** on the [project website](https://wolffsroom.store/SilksongVita/#save).

## Public Beta

This is still a beta release. Unidentified bugs and issues may occur during long sessions. Save your progress at benches often and keep a backup of `ux0:data/HWSilksong_saves/default/`.

## Installation

You need your own Steam copy of Hollow Knight: Silksong (Windows), a hacked PS Vita or PS TV with VitaShell, and about **2.3 GB free** on your memory card.

- Open the [official port website](https://wolffsroom.store/SilksongVita/#patcher) in Chrome or Edge, pick your Steam folder and build the `HWSilksong` folder.
- Having trouble with the browser patcher? Download the **Offline Patcher (CLI .zip)** above, extract it and drag your Steam folder onto `SilksongVita-Patcher.bat` (requires Node.js 18+; optional FFmpeg for cutscenes).
- Copy the `HWSilksong` folder to `ux0:data/` on your PS Vita via VitaShell.
- Install `Silksong-Vita-v0.26-beta.vpk` with VitaShell or directly through the **Wolff's Store** app.
- Launch from LiveArea and wait for the trophy registration window on first boot.

## Reporting a bug

If you run into crashes or bugs, open an issue on the [project GitHub](https://github.com/WolffsRoom/SilksongVita/issues) with the version, where it happened, and `radical.log` or `stall.txt` from `ux0:data/HWSilksong/` (you can enable Developer Logs under Options > Video > Advanced).

## Credits

Original game developed and published by Team Cherry. PS Vita port by Wolff's Room, powered by [Radical](https://github.com/xob0t/radical) by xob0t and [dn2cpp](https://github.com/takuma-komatsu/dn2cpp) by Takuma Komatsu. Thanks to GrapheneCt (CapUnlocker), Rinnegatamante (NoTrpDrm), [bloodorca](https://bloodorca.github.io/hollow/) (Switch save format), and the PS Vita homebrew community.

Unofficial non-commercial fan project. Please support the creators by buying the original game on [Steam](https://store.steampowered.com/app/1030300/).

See you soon, everyone!

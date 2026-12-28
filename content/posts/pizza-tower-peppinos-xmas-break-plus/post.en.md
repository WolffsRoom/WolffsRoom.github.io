---
status: "v0.19 · Playable"
resumo: "Peppino, The Noise and Snick arrive on PS Vita in a festive collection of classic Pizza Tower levels, with a native runtime and handheld-focused optimizations."
chamada: "It's Christmas in Pizza Tower! Explore the Xmas Tower and revisit classic levels with Peppino, The Noise and Snick on PlayStation Vita."
ficha:
  Platform: PlayStation Vita
  Version: "v0.19"
  Engine: GameMaker Studio 2
  Runtime: Butterscotch + VitaGL + OpenAL
  Title ID: PTXMASPL1
  Data: ux0:data/ptxmas/
links:
  Download VPK: https://github.com/WolffsRoom/PizzaTowerXmasBreakVita/releases/download/v0.18/PizzaTowerXmasPlus-v0.19.vpk
fontes:
  GitHub: https://github.com/WolffsRoom/PizzaTowerXmasBreakVita
  Original mod (itch.io): https://angrybirdcooler.itch.io/pizza-tower-peppinos-xmas-break-plus
---

Hey everyone! Wolff here!

**Pizza Tower: Peppino's Xmas Break Plus** has arrived on **PlayStation Vita**! The first public release (v0.19) of this unofficial port of AngryBirdCooler's mod is now available.

Explore the Xmas Tower with **Peppino, The Noise and Snick**, and revisit levels from five classic Pizza Tower builds, including SAGE 2019, Noise's Hardoween, Strongcold, Golf and Grinch Race.

## Highlights

- Native PS Vita controls with PlayStation button prompts.
- Customized Butterscotch runtime with hardware-accelerated rendering via VitaGL.
- PC-prepared BC3 and RGBA4444 textures packed to reduce loading and memory usage.
- OGG music streaming via OpenAL on a dedicated CPU core.
- Festive loading screen, customized LiveArea and shader fixes.

## Installation

**Important: Wolff's Store provides the VPK only. Game data is not included and must be prepared on a PC.**

1. Download and install the VPK via VitaShell or Wolff's Store.
2. On your PC, get the free original mod from [itch.io](https://angrybirdcooler.itch.io/pizza-tower-peppinos-xmas-break-plus) and the patcher referenced in the [GitHub installation guide](https://github.com/WolffsRoom/PizzaTowerXmasBreakVita#installation-guide).
3. Extract the files and drag the mod folder containing `data.win` onto `Patch-XmasBreak-Vita.bat`. Python 3 and FFmpeg are required.
4. Copy the generated `output/ux0/data/ptxmas/` folder to `ux0:data/ptxmas/` on your PS Vita, including `ptxmas_data.pak` and `ptxmas_tex.pak`.
5. Launch the game from LiveArea.

## Requirements

- A modded PS Vita (HENkaku/Ensō), as specified in the project requirements.
- kubridge and FdFix (or a compatible equivalent) and libshacccg.suprx.
- The free original PC mod and game data prepared with the patcher.

## Credits

Tour De Pizza for the original game, AngryBirdCooler for the Peppino's Xmas Break Plus mod, the mod's other contributors, Butterscotch and its contributors, Rinnegatamante for VitaGL, and Wolff's Room for the unofficial PS Vita port.

Happy holidays, everyone!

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
  Download Data: https://github.com/WolffsRoom/PizzaTowerXmasBreakVita/releases/download/v0.18/ptxmas.zip
fontes:
  GitHub: https://github.com/WolffsRoom/PizzaTowerXmasBreakVita
  Original mod (itch.io): https://angrybirdcooler.itch.io/pizza-tower-peppinos-xmas-break-plus
---

Hey everyone! Wolff here!

**Pizza Tower: Peppino's Xmas Break Plus** has arrived on **PlayStation Vita**! The first public release (v0.19) of this unofficial port of AngryBirdCooler's free mod is now available.

Explore the Xmas Tower with **Peppino, The Noise and Snick**, and revisit levels from five classic Pizza Tower builds, including SAGE 2019, Noise's Hardoween, Strongcold, Golf and Grinch Race.

## Highlights

- Native PS Vita controls with PlayStation button prompts.
- Customized Butterscotch runtime with hardware-accelerated rendering via VitaGL.
- Pre-baked BC3 and RGBA4444 textures packed to reduce loading and memory usage.
- OGG music streaming via OpenAL on a dedicated CPU core.
- Festive loading screen, customized LiveArea and shader fixes.
- Debug logging disabled by default (toggleable with **Select** inside the in-game Options menu).

## Installation

Install the VPK and download the data directly through **Wolff's Store** on your PS Vita. The data install destination is `ux0:data/ptxmas/`. If downloading manually from the website, extract `ptxmas.zip` into `ux0:data/` (the ZIP already includes the `ptxmas` folder). Both files must be directly inside `ux0:data/ptxmas/`: `ptxmas_data.pak` and `ptxmas_tex.pak`. Do not create a second nested `ptxmas` folder.

If you prefer to build the data yourself on PC from the [official itch.io mod page](https://angrybirdcooler.itch.io/pizza-tower-peppinos-xmas-break-plus), the drag-and-drop patcher (`PizzaTowerXmasPlus-Patcher.zip`) is also available in the [GitHub installation guide](https://github.com/WolffsRoom/PizzaTowerXmasBreakVita#installation-guide).

## Requirements

- A modded PS Vita (HENkaku/Ensō).
- kubridge and FdFix (or a compatible equivalent) and libshacccg.suprx.

## Credits

Tour De Pizza for the original game, AngryBirdCooler for the Peppino's Xmas Break Plus mod, the mod's other contributors, Butterscotch and its contributors, Rinnegatamante for VitaGL, and Wolff's Room for the unofficial PS Vita port.

Happy holidays, everyone!
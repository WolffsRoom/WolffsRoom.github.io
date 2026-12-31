---
titulo: "[CANCELED] HKV-3DS - Rebuilding the Hollow Knight 3DS Port for PS Vita"
tag: "News · HKV-3DS · PS Vita"
status: "Canceled"
resumo: "HKV-3DS has been canceled due to limitations in the 3DS codebase and the availability of more promising approaches for Hollow Knight on PS Vita."
chamada: "HKV-3DS has been canceled. Learn why and explore alternative approaches toward a definitive Hollow Knight experience on PS Vita."
ficha:
  Project: HKV-3DS for PS Vita
  Platform: PlayStation Vita
  Based on: Hollow Knight Nintendo 3DS port
  Status: Canceled
fontes:
  Original project (silviognotti): https://github.com/silviognotti/HK3DS
---

After further evaluation, I have decided to **cancel the HKV-3DS project**, which aimed to rebuild the Hollow Knight Nintendo 3DS port, originally developed by silviognotti, for PlayStation Vita.

## What was accomplished

The project reached **internal version v0.19**, with a native ARM build compiled using VitaSDK. It reused the HK3DS C engine and adapted its subsystems to PS Vita, without relying on Unity or Nintendo 3DS emulation.

- **Graphics backend:** a Citro2D/Citro3D compatibility prototype, initially using VitaGL and later Vita2D/GXM. Work included PICA texture conversion, sprite batching, blending, texture caching, and 960×544 rendering.
- **Interface and controls:** adapted menus, HUD, inventory, map, journal, and controls for a single screen, along with opening-video support and localization resources. The interface still did not fully match the original game's behavior.
- **Audio:** a native SceAudioOut stereo mixer with 24 logical voices, resampling, looping, and streaming, as well as audio conversion and caching mechanisms.
- **Conversion pipeline:** integrated 457 room files and 921 scene links; 29 links were restored, while six remained unresolved in the audit. Asset processing and conversion were performed locally, without including the game's commercial data in the VPKs.
- **Testing:** internal builds ran on Vita3K and real PS Vita hardware. Logs from v0.11 confirm startup and transitions between four pilot rooms (Tutorial, Dirtmouth, and Crossroads). Version v0.19 was compiled, but the full campaign and its stability were not validated.

## Technical challenges

- **Visual fidelity:** missing textures, scenery layers, and objects; parallax, lighting, and color issues. The exported Unity shaders lacked their original implementations, requiring approximations and further work.
- **Compatibility:** early VitaGL tests resulted in a black screen, and v0.10 suffered a startup crash on real Vita hardware related to executable relocations. A fix was included in v0.11, although not all compatibility issues were resolved.
- **Performance and memory:** HD atlases, caches, and texture conversion put pressure on memory and rendering time. One Crossroads section recorded approximately 41 FPS in the emulator in v0.17; this is not a hardware benchmark. The 60 FPS target was not verified.
- **Content and gameplay:** despite the expanded room pipeline, unresolved scene links and differences in interactions, physics, and interface behavior remained, along with pending validation of audio and full game progression.

The work demonstrated the technical feasibility of adapting the C engine to PS Vita, but also highlighted the substantial reconstruction required to produce a complete and faithful version.

## Reasons for cancellation

- The Nintendo 3DS port is incomplete, with significant portions of the original game missing and several graphical issues, including missing textures and visually broken environments.
- Future development and support for the 3DS version are unlikely.
- Considering the available alternatives, the most promising approaches toward a definitive Hollow Knight experience on PS Vita are continuing with the native backport while optimizing the most demanding scripts, using a custom engine such as Radical, or developing a dedicated engine written entirely in C specifically for Hollow Knight.

This cancellation applies **exclusively to the approach based on the Nintendo 3DS port**.

Thank you for your interest and support!

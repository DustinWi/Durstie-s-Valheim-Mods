# Durstie's Valheim Mods

Mods and mod packs for Valheim servers on Durstie's portal. Server owners see them in the portal's mod list as "Durstie's collection", next to the mods from Thunderstore.

**A note on how these mods are made:** I build these mods with the help of AI coding agents. I'm telling you so you know how they're made. If you'd rather not use tools made with AI, I respect that, and I want you to have what you need to make that choice.

## Made for vanilla (Xbox) players

All of these mods are aimed at servers with vanilla players, including Xbox players, who can't install mods. Each mod is flagged with how well it works for them:

| Flag | What it means |
|---|---|
| **Full** | Vanilla players can use every feature of the mod. |
| **Partial** | Some features may not work, or may work differently, for vanilla players. It won't stop them from connecting and playing. |
| **No Support** | The mod doesn't work with vanilla players. They may or may not be able to connect, and if they do, the game may be unstable. |

## Mods

| Mod | What it does | Vanilla players | Docs |
|---|---|---|---|
| [Valheim NPCs](packages/ValheimNpcs/README.md) (`Durstie-ValheimNpcs`) | Server-side NPCs. Make creatures surrender, recruit them, and have them follow you, fight, gather, hunt, build from blueprints and work shops (cook, repairman, maintenance worker, farmer). Players need nothing installed: everything is typed in chat (`npc list`). | Full | [README](packages/ValheimNpcs/README.md) · [Field guide](docs/ValheimNpcs/guide.html) |

### Installing a mod

On Durstie's portal, pick the mod from "Durstie's collection" and the portal installs it with its dependencies.

On your own dedicated server, install [BepInExPack_Valheim](https://thunderstore.io/c/valheim/p/denikson/BepInExPack_Valheim/), download the mod's zip from [Releases](https://github.com/DustinWi/Durstie-s-Valheim-Mods/releases), and copy its `plugins/` folder into `BepInEx/plugins/<Name>/` and its `config/` folder (if any) into `BepInEx/config/`. Each mod's README covers its own setup.

The field guide is a single HTML page: download it and open it in a browser.

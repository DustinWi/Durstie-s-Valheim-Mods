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
| [Valheim NPCs](packages/ValheimNpcs/) (`Durstie-ValheimNpcs`) | Server-side NPCs. Make creatures surrender, recruit them, and have them follow you, fight, gather, hunt, build from blueprints and work shops (cook, repairman, maintenance worker, farmer). Players need nothing installed: everything is typed in chat (`npc list`). | Full | [README](packages/ValheimNpcs/README.md) · [Field guide](docs/ValheimNpcs/guide.html) |

### Installing a mod

On Durstie's portal, pick the mod from "Durstie's collection" and the portal installs it with its dependencies.

On your own dedicated server, install [BepInExPack_Valheim](https://thunderstore.io/c/valheim/p/denikson/BepInExPack_Valheim/), download the mod's zip from [Releases](https://github.com/DustinWi/Durstie-s-Valheim-Mods/releases), and copy its `plugins/` folder into `BepInEx/plugins/<Name>/` and its `config/` folder (if any) into `BepInEx/config/`. Each mod's README covers its own setup.

The field guide is a single HTML page: download it and open it in a browser.

## How it works

Each folder in `packages/` is one package in [Thunderstore format](https://thunderstore.io/c/valheim/create/docs/). In the portal it's called `Durstie-<Name>`.

```
packages/<Name>/
  manifest.json   name, version_number, website_url, description, dependencies
  icon.png        256 x 256 PNG
  README.md
  plugins/...     the mod's files, if it has any
```

A **mod pack** is a package with no files of its own. It only lists other mods in `dependencies`, and the portal installs them together. A dependency is `Owner-Name-version`, for example `denikson-BepInExPack_Valheim-5.4.2333`. It can be a Thunderstore mod or another package here (`Durstie-<Name>-<version>`).

The portal always installs the newest version it knows of each dependency. A dependency only needs a version that exists.

## Publishing a change

1. Add or change a folder in `packages/` and raise `version_number` in its `manifest.json`.
2. Open a pull request. The **check** workflow checks every package.
3. Merge it. The **release** workflow publishes a release named `<Name>-<version>` with the zip and its `manifest.json`. The portal picks it up within 6 hours.

A release is never changed after it's published. The portal records each file's fingerprint the first time and refuses a file that changes later. To fix a package, raise its version.

Run the check yourself with `python3 scripts/check.py`.

# Durstie's Valheim Mods

Mods and mod packs for Valheim servers on Durstie's portal. Server owners see them in the portal's mod list as "Durstie's collection", next to the mods from Thunderstore.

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

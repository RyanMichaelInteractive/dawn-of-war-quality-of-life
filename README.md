# Quality of Life Collection

**Dawn of War: Definitive Edition** · **0.9.0-rc3** · Free, unofficial single-player mod by **Ryan Michael Interactive**

Keep builders on the job when you select your army. Switch between infantry and vehicles, adjust the pace of battle and choose whether squads replace their losses automatically. Necron players also get repair assignments and a base overview.

**[View Quality of Life Collection on ModDB ↗](https://www.moddb.com/games/warhammer-40000-dawn-of-war-definitive-edition/addons/dawn-of-war-quality-of-life-collection)** · [Installation](#installation) · [Related collections](#related-collections)

![Space selects the army, Shift+I infantry, Shift+V vehicles, Shift+R reinforcement and Shift+M idle Necron military.](guide.svg)

## Field guide

| Action | Shortcut |
| --- | --- |
| Select units except builders | <kbd>Space</kbd> |
| Select infantry or vehicles | <kbd>Shift</kbd> + <kbd>I</kbd> or <kbd>Shift</kbd> + <kbd>V</kbd> |
| Include all squads | <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>J</kbd> |
| Toggle automatic reinforcement | <kbd>Shift</kbd> + <kbd>R</kbd> |
| Change speed or return to the default | <kbd>−</kbd> / <kbd>=</kbd> or <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>L</kbd> |

**Reinforcement starts off.** Press Shift+R or click the three-person button to replenish eligible squads, including newly produced ones. Orders spend resources at normal costs without a reserve. Turning the feature off leaves existing orders in the queue. The setting follows the mission save.

**Playing Necrons** · Use Shift+Space to cycle idle Builder Scarabs, Shift+M for deployed idle military and Shift+B for damaged buildings. Select a single Builder Scarab and press Ctrl+Shift+R to toggle nearby repairs while idle. The HUD tracks idle units, generators, turret slots, point development and damaged buildings.

General controls target all four Definitive Edition campaigns and skirmish. Necron management targets Dark Crusade, Soulstorm and skirmish. Mission coverage was sampled. Scripted missions may reserve the repair slot, and older saves may log missing-rule warnings. Keep a separate save slot and the same version throughout a playthrough.

## Installation

Use the **[complete ModDB download](https://www.moddb.com/games/warhammer-40000-dawn-of-war-definitive-edition/addons/dawn-of-war-quality-of-life-collection)** when available. The listing may be unavailable during moderation. This repository contains selected installer source for inspection. GitHub’s source ZIP cannot install the mod.

| Environment | Coverage |
| --- | --- |
| English Steam build 27110885 · W40k.exe 2.11.1.1 | Offline single player, default game |
| macOS with CrossOver | Tested |
| Native Windows installation and gameplay | **Unverified** |
| Multiplayer, other builds, languages and unrelated mods | Unverified |

1. Exit the game. Back up your profile and saves and note any Steam launch options. Remove earlier versions using their original installers.
2. Extract the entire ModDB ZIP outside the game folder. Keep the extracted folder for removal. Windows setup uses [Python 3.9 or newer](https://www.python.org/downloads/windows/) with the Python launcher and Tcl/Tk.
3. Open `Setup.cmd` from the full package and choose the directory containing `W40k.exe`. In Steam, **Manage → Browse local files** locates it. Choose **Check → Install**. If a conflict appears, preserve the existing files and check the bundled instructions.
4. Set Steam launch options to `-dev` and start the default game. This also enables developer shortcuts. Use a single-player skirmish for your first check.

**CrossOver** · From the complete extracted package, replace GAME with the full Mac path to the game directory inside the intended bottle.

```sh
python3 manage.py check "GAME"
python3 manage.py install "GAME"
python3 manage.py verify "GAME"
```

**Removal** · If the optional Ryan Keys preset was installed, restore your previous preset first and follow the package README to remove Ryan Keys. Close the game. From that same package, choose **Setup.cmd → Uninstall** or run `python3 manage.py uninstall "GAME"` on macOS. A receipt or hash mismatch stops removal. Keep any edits and investigate before retrying. Restore previous Steam launch options when no remaining mod needs `-dev`.

## Source in this repository

The three files below come directly from the **0.9.0-rc3** installer. They show how the package checks the destination, handles conflicts and verifies installed files before removal.

- [Setup.cmd](Setup.cmd) checks the Windows Python environment.
- [Setup.py](Setup.py) provides the folder picker and confirmation dialogs.
- [manage.py](manage.py) checks hashes, installs files and keeps a separate receipt for this collection.

The package data, game-specific helpers (including `stock.py`), patches, game scripts and artwork are excluded. Run setup only from the full package. No downloadable mod archive is hosted here.

## Related collections

Each collection works independently. The three versions were also tested together.

- [Necron Colours](https://github.com/RyanMichaelInteractive/dawn-of-war-necron-colours) · 0.9.0-rc2 — battlefield colour cues
- [Necron Enhanced Portraits & Icons](https://github.com/RyanMichaelInteractive/dawn-of-war-necron-portraits) · 0.9.0-rc1 — unit portraits and disabled icons

## Credits and rights

Original controls and independent reinforcement system by Ryan Michael Interactive. AI tools assisted with development, testing and documentation. The reference diagram was created for this guide. Warhammer 40,000 and Dawn of War belong to their respective rights holders. No affiliation or endorsement is implied.

This is a free, noncommercial project. No additional redistribution licence is granted. See [Relic’s modding terms](https://content.relic.com/legal/eula_terms.html).

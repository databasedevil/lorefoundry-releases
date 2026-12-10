<p align="center">
  <img src="assets/banner.png" alt="LoreFoundry: organise the characters, places, factions and history of your worlds. By DigitalSerpent." width="100%">
</p>

<p align="center">
  <a href="https://github.com/databasedevil/lorefoundry-releases/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/databasedevil/lorefoundry-releases?label=latest&color=a594f9&style=flat-square"></a>
  <img alt="Windows 10 and 11" src="https://img.shields.io/badge/Windows-10%20%7C%2011-a594f9?style=flat-square">
  <img alt="Updates itself" src="https://img.shields.io/badge/updates-automatic-a594f9?style=flat-square">
</p>

**LoreFoundry** is a Windows app for building fictional worlds: the people, places, factions and history in them, and the stories set there. It's made for novelists, game masters and worldbuilders. Everything about a world lives in a single `.lore` file, photos included, so a world is easy to back up, move or share.

## Download

Get the latest version from the **[Releases page](https://github.com/databasedevil/lorefoundry-releases/releases/latest)**:

| File | What it is |
| --- | --- |
| **`LoreFoundry-win-Setup.exe`** | The installer. Recommended for most people. |
| `LoreFoundry-win-Portable.zip` | The app in a zip, for running from any folder or a USB stick. |

The other files on a release (`.nupkg` and `releases.win.json`) are what LoreFoundry downloads when it updates itself. You don't need them.

### Installing

1. Download `LoreFoundry-win-Setup.exe` and run it. It installs for your Windows account only, so it doesn't ask for administrator rights, and it adds Start menu and desktop shortcuts.
2. The first time LoreFoundry starts, read and accept the [license agreement](LICENSE.txt).
3. A short welcome tour shows you around. You can take it again any time from **Help → Welcome Tour**.

For the portable version, unzip `LoreFoundry-win-Portable.zip` into a folder you can write to and run `LoreFoundry.exe`.

> **"Windows protected your PC"?** LoreFoundry isn't code-signed yet, so Windows SmartScreen may warn about an unrecognised app the first time you run the installer. Click **More info**, then **Run anyway**. You'll only see this once. Updates install without the warning.

### Updates

LoreFoundry keeps itself up to date. When it starts, it checks quietly for a new version and downloads it in the background. When the update is ready, the status bar tells you. Click there, or use **Help → Check for Updates**, to restart into the new version. LoreFoundry saves your work first. If you'd rather not restart, the update installs the next time you open LoreFoundry. You can turn the automatic check off in **Help → Check for Updates**.

Updates change only the app, never your worlds. It's still wise to keep a backup of your `.lore` files.

### Uninstalling

Open **Settings → Apps → Installed apps**, find LoreFoundry and choose **Uninstall**. Your worlds are separate files, so uninstalling doesn't delete them.

## System requirements

- Windows 10 or Windows 11, 64-bit (x64).
- A few hundred MB of free disk space. Nothing else to install: .NET is built in.
- Profile pages, the dashboard and help use the Microsoft Edge WebView2 runtime, which comes with Windows 10 and 11.
- An internet connection only for checking for updates. Everything else works offline.

## What you can do with it

**Your world's people, places and things**
- **Profiles** for characters, places and factions, plus any types you invent (creatures, items, religions…), each with a portrait, photos and fields you can arrange however you like.
- **Links and memberships** that read correctly from both sides, a **relationship graph** of who's connected to whom, and **family trees** drawn from parent and spouse links.
- **Wiki links**: type `[[Name]]` anywhere and it becomes a clickable link, and every page lists where it's mentioned.
- **Languages, religions, cultures, economies, trade routes, magic systems, technology, creatures and plants**, all ready to add from the World menu.
- **Military forces**, units, rank ladders, equipment and wars, with sides that people and factions can join or switch.

**History and geography**
- **Timeline** of events with categories, eras and custom calendars that you can zoom, pan and filter.
- **Maps** with pins, borders, fronts and marches. Drag the time slider to watch borders shift and armies move year by year.
- **Continuity check**, which finds contradictions such as someone at an event after they died.

**Writing and play**
- **Manuscript editor** with chapters, scenes, statuses, word goals, writing streaks and a distraction-free **Focus** mode.
- **Plot board**: a corkboard of your story with point-of-view tracking and who's where in each scene.
- **Session notes** for tabletop campaigns, with **random generators** for NPCs, taverns, rumours, loot and your own tables.
- **Mood boards** for the look and feel of anything in your world.

**Getting around**
- A **dashboard** for each world, **go to anything** (Ctrl+P), tags, saved views, search, back and forward, and **version history** for every profile.
- **Export** to Markdown (it opens as an Obsidian vault) or a single HTML page. **Import** from Obsidian or any folder of Markdown notes.
- **Themes**: seven built-in looks, plus your own made in the theme editor.

## Help and feedback

Press **F1** in LoreFoundry for the built-in help, or see **Help → Keyboard Shortcuts**. To report a problem or suggest something, [open an issue](https://github.com/databasedevil/lorefoundry-releases/issues). If LoreFoundry ever crashes, the details are saved to `%AppData%\LoreFoundry\crash.log`, and attaching that file helps a lot.

## License

LoreFoundry is **proprietary software** by **DigitalSerpent**. It's licensed, not sold, under the [LoreFoundry End User License Agreement](LICENSE.txt), which you accept when you first run it. This repository holds release builds only. The source code isn't public. The worlds and writing you create with LoreFoundry are yours.

Copyright © 2026 DigitalSerpent. All rights reserved.

# cinnamon-theme-dco

![Thumbnail](cinnamon/thumbnail.png)

**DCO** is a dark theme for Cinnamon, derived from Mint-Y-Dark-Blue, with the panel and the menus inspired by the Windows 11 dark mode. It ships with the **Slot-Light-Icons** icon pack and a start menu applet that opens centered on the screen.

## Screenshots

### Panel

![Panel](docs/panel.png)

### Menu

![Menu](docs/start-menu.png)

## What is included

| Item | Description |
| --- | --- |
| GTK 2/3/4 and libadwaita themes | Mint-Y-Dark-Blue as the base, renamed to DCO |
| Shell theme (`cinnamon/`) | 48 px translucent panel, 24 px icons, square buttons, a blue line under the focused window and a gray one under the open ones. Windows 11 style menus and popups |
| Window borders (`metacity-1/`) | The Mint-Y ones |
| Icons (`icons/Slot-Light-Icons`) | The icon pack the theme is built on |
| Icons (`icons/Slot-Light-Win11-Icons`) | Sits on top of Slot-Light-Icons and replaces the window controls (minimize, maximize, restore, close) with the flat Windows 11 / VS Code ones. This is the default icon theme of DCO |
| Menu applet (`applets/menu@cinnamon.org`) | The Cinnamon menu, changed to open centered on the monitor, along the position of the panel |
| Start icon (`assets/start.svg`) | Tux |

## Requirements

- Cinnamon 6.x (tested on 6.6.9)
- The Segoe UI font is optional; without it the panel uses Noto Sans

## Installation

```bash
git clone git@github.com:dcotecnologia/cinnamon-theme-dco.git ~/Workspace/dco/cinnamon-theme-dco
cd ~/Workspace/dco/cinnamon-theme-dco
./install.sh --apply
```

With `--apply` the script also activates the theme, sets up the panel as in the screenshots (see below) and restarts Cinnamon.

Without `--apply` the script only installs (links in `~/.themes` and `~/.local/share/icons` for both icon packs, and the applet in `~/.local/share/cinnamon/applets`) and you pick the theme in **Settings → Themes**.

Then reload Cinnamon with `Ctrl+Alt+Esc`.

### Panel settings

A few things live in the Cinnamon settings, not in the theme. `--apply` sets them through `tools/setup_panel.py`; without it, set them by hand:

- Panel at the bottom of the screen, 48 px high.
- Menu and **Grouped window list** in the center zone of the panel.
- Icons of the center zone at 24 px (`org.cinnamon panel-zone-icon-sizes`).
- Window title of the window list buttons turned off.
- Menu icon pointing to `assets/start.svg` (setting of the Menu applet).
- Clock with the format `%H:%M\n%d/%m/%Y`.

The panel must be 48 px high: the window list buttons are 38 px plus a 3 px line under them, and a lower panel cuts off the lines under the open and focused windows.

The layout the panel had before the first `--apply` is saved in `~/.local/share/cinnamon-theme-dco/panel-backup.json`, and `./uninstall.sh --restore` puts it back.

## Packages

The theme can also be packaged for the main families of Linux distributions (`make help` lists everything):

| Command | Result | Distributions |
| --- | --- | --- |
| `make deb` | `dist/dco-cinnamon-theme_<version>_all.deb` | Debian, Ubuntu, Linux Mint |
| `make rpm` | `dist/dco-cinnamon-theme-<version>-1.noarch.rpm` | Fedora (needs `rpmbuild`) |
| `make arch` | `dist/dco-cinnamon-theme-<version>-1-any.pkg.tar.zst` | Arch Linux, Manjaro (needs `zstd`) |
| `make tar` | `dist/dco-cinnamon-theme-<version>.tar.gz` | any |
| `make packages` | all of the above | |

The packages install the theme in `/usr/share/themes/DCO` and the icons in `/usr/share/icons`. After installing, each user runs `dco-theme-setup --apply` to install the centered menu applet, activate the theme and set up the panel.

The packages of each version are built by the **Release** workflow when a `v*` tag is pushed, and are published on the releases page of the repository. The version is in the `VERSION` file and must match the tag.

## Uninstallation

```bash
./uninstall.sh --restore
```

This removes the installed links and the applet, goes back to Mint-Y-Dark-Blue and restores the panel layout saved by `--apply`. Without `--restore` the current Cinnamon settings are not changed. Reload Cinnamon (`Ctrl+Alt+Esc`) afterwards.

## Limitations

- Cinnamon cannot blur (acrylic/mica) the panel; there is only transparency.
- The indicator of the focused window takes the whole width of the button, not the short pill of Windows 11.
- The menu keeps the layout of Cinnamon, without the grid of pinned apps of Windows 11.

## License

The DCO theme is distributed under the [GNU General Public License, version 3](LICENSE).

It includes and derives from works by others, all under GPL-compatible licenses. Their authors and licenses are listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md):

- **Mint-Y** (GTK, shell and window border themes), by Linux Mint, based on the Arc theme by horst3180: GPL-3.0.
- **Slot-Light-Icons**, by l4k1 ([source](https://github.com/L4ki/Slot-Plasma-Themes)): GPL-3.0. It is shipped unmodified in `icons/Slot-Light-Icons`, with its license and a notice.
- **Slot-Light-Win11-Icons**: a derivative of Slot-Light-Icons that only replaces the window controls. It stays under GPL-3.0 and its modifications are stated in `icons/Slot-Light-Win11-Icons/NOTICE.md`.
- **Menu applet**, by the Cinnamon project: GPL-2.0-or-later.

The packages (`.deb`, `.rpm`, Arch) install the license and the notices in `/usr/share/licenses/dco-cinnamon-theme`.

The icons are not the work of the DCO theme author, who claims no rights over them.

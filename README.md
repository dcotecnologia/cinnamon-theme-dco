# cinnamon-theme-dco

![Thumbnail](cinnamon/thumbnail.png)

**DCO** is a dark theme for Cinnamon, derived from Mint-Y-Dark-Blue, with the panel and the menus inspired by the Windows 11 dark mode. It ships with the **Slot-Light-Icons** icon pack and a start menu applet that opens centered on the screen.

## Screenshots

**Panel**

![Panel](docs/panel.png)

**Menu**

![Menu](docs/start-menu.png)

## What is included

| Item | Description |
| --- | --- |
| GTK 2/3/4 and libadwaita themes | Mint-Y-Dark-Blue as the base, renamed to DCO |
| Shell theme (`cinnamon/`) | 48 px translucent panel, 24 px icons, rounded buttons, a blue line under the focused window and a gray one under the open ones. Windows 11 style menus and popups |
| Window borders (`metacity-1/`) | The Mint-Y ones |
| Icons (`icons/Slot-Light-Icons`) | The default icon pack of the theme |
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

Without `--apply` the script only installs (links in `~/.themes` and `~/.local/share/icons`, and the applet in `~/.local/share/cinnamon/applets`) and you pick the theme in **Settings → Themes**.

Then reload Cinnamon with `Ctrl+Alt+Esc`.

### Manual panel settings

A few things live in the Cinnamon settings, not in the theme:

- Panel at the bottom of the screen, 48 px high.
- Menu and **Grouped window list** in the center zone of the panel.
- Icons of the center zone at 24 px (`org.cinnamon panel-zone-icon-sizes`).
- Window title of the window list buttons turned off.
- Menu icon pointing to `assets/start.svg` (setting of the Menu applet).
- Clock with the format `%H:%M\n%d/%m/%Y`.

## Packages

The theme can also be packaged for the main families of Linux distributions (`make help` lists everything):

| Command | Result | Distributions |
| --- | --- | --- |
| `make deb` | `dist/dco-cinnamon-theme_<version>_all.deb` | Debian, Ubuntu, Linux Mint |
| `make rpm` | `dist/dco-cinnamon-theme-<version>-1.noarch.rpm` | Fedora (needs `rpmbuild`) |
| `make arch` | `dist/dco-cinnamon-theme-<version>-1-any.pkg.tar.zst` | Arch Linux, Manjaro (needs `zstd`) |
| `make tar` | `dist/dco-cinnamon-theme-<version>.tar.gz` | any |
| `make packages` | all of the above | |

The packages install the theme in `/usr/share/themes/DCO` and the icons in `/usr/share/icons`. After installing, each user runs `dco-theme-setup --apply` to install the centered menu applet and activate the theme.

The packages of each version are built by the **Release** workflow when a `v*` tag is pushed, and are published on the releases page of the repository. The version is in the `VERSION` file and must match the tag.

## Uninstallation

```bash
./uninstall.sh --restore
```

This removes the installed links and the applet and goes back to Mint-Y-Dark-Blue. Without `--restore` the current Cinnamon settings are not changed. Reload Cinnamon (`Ctrl+Alt+Esc`) afterwards.

## Limitations

- Cinnamon cannot blur (acrylic/mica) the panel; there is only transparency.
- The indicator of the focused window takes the whole width of the button, not the short pill of Windows 11.
- The menu keeps the layout of Cinnamon, without the grid of pinned apps of Windows 11.

## Credits

- Base: [Mint-Y](https://github.com/linuxmint/mint-y-theme), from Linux Mint (GPL-3.0).
- Icons: Slot-Light-Icons, by l4k1. Check the license of the pack in `icons/Slot-Light-Icons`.

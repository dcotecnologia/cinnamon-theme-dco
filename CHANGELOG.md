# Changelog

All notable changes to this project will be documented in this file. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.1.0] - 2026-12-05

### Fixed

- `install.sh --apply` and `dco-theme-setup --apply` set up the panel as in the screenshots (bottom, 48 px, menu and grouped window list in the center, 24 px icons, Tux start icon, two-line clock). Before, a panel lower than 48 px cut off the lines under the open and focused windows by @danilogco
- `uninstall.sh --restore` puts back the panel layout saved before the first `--apply` by @danilogco
- `dco-theme-setup --apply` restarts Cinnamon, like `install.sh --apply` by @danilogco
- The lines under the open and focused windows show the same way on any PC: they no longer depend on a 48 px panel (the buttons follow the panel height), they sit 4 px away from the screen edge on a bottom, left or right panel, they work with the panel in any position and with the classic window list too, and the gray one is lighter (60% white instead of 35%) by @danilogco

## [1.0.1] - 2026-11-30

### Fixed

- The window controls in the title bar are closer together, with the same spacing as the VS Code ones by @danilogco
- `install.sh --apply` restarts Cinnamon so the theme is reloaded, and reports that the theme was activated by @danilogco
- The menu icon follows the panel icon size of the system, and the menu button has the same size as the app buttons in the center of the panel by @danilogco

## [1.0.0] - 2026-11-27

### Added

- The DCO theme for Cinnamon, in the style of the Windows 11 dark mode: translucent 48 px panel, rounded buttons, a blue line under the focused window and a gray one under the open ones, and Windows 11 style menus by @danilogco
- The Slot-Light-Icons icon pack, shipped with the theme, and the Slot-Light-Win11-Icons pack on top of it, which gives the window controls the flat Windows 11 look by @danilogco
- A start menu applet that opens centered on the monitor, and a Tux icon for its button by @danilogco
- `install.sh` and `uninstall.sh` by @danilogco
- The GPL-3.0 `LICENSE`, `THIRD_PARTY_NOTICES.md`, and a license and notice inside each icon pack, so the third-party works are credited and their licenses followed by @danilogco
- A `Makefile` and `tools/package.py` that build the theme as a `.deb`, an `.rpm`, an Arch Linux package and a generic `.tar.gz` by @danilogco
- CI and Release workflows: the CI lints the scripts and builds the packages, the Release publishes them on a GitHub release when a `v*` tag is pushed by @danilogco

[Unreleased]: https://github.com/dcotecnologia/cinnamon-theme-dco/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/dcotecnologia/cinnamon-theme-dco/compare/v1.0.1...v1.1.0
[1.0.1]: https://github.com/dcotecnologia/cinnamon-theme-dco/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/dcotecnologia/cinnamon-theme-dco/releases/tag/v1.0.0

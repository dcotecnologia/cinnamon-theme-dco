# Changelog

All notable changes to this project will be documented in this file. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.1] - 2026-11-30

### Added

- A `.vscode/settings.json` that silences the editor warning about `@define-color`, a GTK CSS rule by @danilogco

### Changed

- The window controls in the title bar are closer together, with the same spacing as the VS Code ones by @danilogco
- `install.sh --apply` restarts Cinnamon so the theme is reloaded, and reports that the theme was activated by @danilogco

### Fixed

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

[Unreleased]: https://github.com/dcotecnologia/cinnamon-theme-dco/compare/v1.0.1...HEAD
[1.0.1]: https://github.com/dcotecnologia/cinnamon-theme-dco/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/dcotecnologia/cinnamon-theme-dco/releases/tag/v1.0.0

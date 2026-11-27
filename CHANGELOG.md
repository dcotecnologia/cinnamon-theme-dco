# Changelog

All notable changes to this project will be documented in this file. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.0] - 2026-11-27

### Added

- The DCO theme for Cinnamon, in the style of the Windows 11 dark mode: translucent 48 px panel, rounded buttons, a blue line under the focused window and a gray one under the open ones, and Windows 11 style menus by @danilogco
- The Slot-Light-Icons icon pack, shipped with the theme and set as its icon theme by @danilogco
- A start menu applet that opens centered on the monitor, and a Tux icon for its button by @danilogco
- `install.sh` and `uninstall.sh` by @danilogco
- A `Makefile` and `tools/package.py` that build the theme as a `.deb`, an `.rpm`, an Arch Linux package and a generic `.tar.gz` by @danilogco
- CI and Release workflows: the CI lints the scripts and builds the packages, the Release publishes them on a GitHub release when a `v*` tag is pushed by @danilogco

[Unreleased]: https://github.com/dcotecnologia/cinnamon-theme-dco/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/dcotecnologia/cinnamon-theme-dco/releases/tag/v1.0.0

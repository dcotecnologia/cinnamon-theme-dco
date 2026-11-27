#!/usr/bin/env bash
# Installs the DCO theme, the Slot-Light-Icons icon pack and the centered start-menu applet.
set -euo pipefail
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

mkdir -p ~/.themes ~/.local/share/icons ~/.local/share/cinnamon/applets
ln -sfnT "$SRC" ~/.themes/DCO
ICON_DST=~/.local/share/icons/Slot-Light-Icons
if [[ -d "$ICON_DST" && ! -L "$ICON_DST" ]]; then
  echo "Slot-Light-Icons already installed as a real directory; keeping it."
else
  ln -sfnT "$SRC/icons/Slot-Light-Icons" "$ICON_DST"
fi
rm -rf ~/.local/share/cinnamon/applets/menu@cinnamon.org
cp -a "$SRC/applets/menu@cinnamon.org" ~/.local/share/cinnamon/applets/

if [[ "${1:-}" == "--apply" ]]; then
  gsettings set org.cinnamon.theme name 'DCO'
  gsettings set org.cinnamon.desktop.interface gtk-theme 'DCO'
  gsettings set org.cinnamon.desktop.wm.preferences theme 'DCO'
  gsettings set org.cinnamon.desktop.interface icon-theme 'Slot-Light-Icons'
fi
echo "DCO installed. Use --apply to activate it."

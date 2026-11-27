#!/usr/bin/env bash
# Installs the DCO theme, the Slot-Light-Icons icon pack and the centered start-menu applet.
set -euo pipefail
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

mkdir -p ~/.themes ~/.local/share/icons ~/.local/share/cinnamon/applets
ln -sfnT "$SRC" ~/.themes/DCO
# Slot-Light-Win11-Icons (the Windows 11 window controls) sits on top of Slot-Light-Icons
for pack in Slot-Light-Icons Slot-Light-Win11-Icons; do
  dst=~/.local/share/icons/$pack
  if [[ -d "$dst" && ! -L "$dst" && "$pack" == "Slot-Light-Icons" ]]; then
    echo "Slot-Light-Icons already installed as a real directory; keeping it."
  else
    ln -sfnT "$SRC/icons/$pack" "$dst"
  fi
done
rm -rf ~/.local/share/cinnamon/applets/menu@cinnamon.org
cp -a "$SRC/applets/menu@cinnamon.org" ~/.local/share/cinnamon/applets/

if [[ "${1:-}" == "--apply" ]]; then
  gsettings set org.cinnamon.theme name 'DCO'
  gsettings set org.cinnamon.desktop.interface gtk-theme 'DCO'
  gsettings set org.cinnamon.desktop.wm.preferences theme 'DCO'
  gsettings set org.cinnamon.desktop.interface icon-theme 'Slot-Light-Win11-Icons'
fi
echo "DCO installed. Use --apply to activate it."

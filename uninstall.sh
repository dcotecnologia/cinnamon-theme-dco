#!/usr/bin/env bash
# Removes the DCO theme links and the patched menu applet, and restores the previous look.
set -euo pipefail

[[ -L ~/.themes/DCO ]] && rm -f ~/.themes/DCO
[[ -L ~/.local/share/icons/Slot-Light-Icons ]] && rm -f ~/.local/share/icons/Slot-Light-Icons
rm -rf ~/.local/share/cinnamon/applets/menu@cinnamon.org

if [[ "${1:-}" == "--restore" ]]; then
  gsettings set org.cinnamon.theme name 'cinnamon'
  gsettings set org.cinnamon.desktop.interface gtk-theme 'Mint-Y-Dark-Blue'
  gsettings set org.cinnamon.desktop.wm.preferences theme 'Mint-Y'
fi
echo "DCO removed. Use --restore to go back to Mint-Y-Dark-Blue. Restart Cinnamon (Ctrl+Alt+Esc)."

#!/usr/bin/env bash
# Removes the DCO theme links and the patched menu applet, and restores the previous look.
set -euo pipefail

[[ -L ~/.themes/DCO ]] && rm -f ~/.themes/DCO
for pack in Slot-Light-Icons Slot-Light-Win11-Icons; do
  [[ -L ~/.local/share/icons/$pack ]] && rm -f ~/.local/share/icons/$pack
done
rm -rf ~/.local/share/cinnamon/applets/menu@cinnamon.org

if [[ "${1:-}" == "--restore" ]]; then
  gsettings set org.cinnamon.theme name 'cinnamon'
  gsettings set org.cinnamon.desktop.interface gtk-theme 'Mint-Y-Dark-Blue'
  gsettings set org.cinnamon.desktop.wm.preferences theme 'Mint-Y'
  python3 "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")/tools/setup_panel.py" --restore
fi
echo "DCO removed. Use --restore to go back to Mint-Y-Dark-Blue. Restart Cinnamon (Ctrl+Alt+Esc)."

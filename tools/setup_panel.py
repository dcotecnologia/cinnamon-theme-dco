#!/usr/bin/env python3
"""Sets up the Cinnamon panel the way the DCO screenshots show it.

    setup_panel.py START_ICON     lays out the panel (saving the previous layout first)
    setup_panel.py --restore      puts back the layout saved before the first run

The layout: the first panel at the bottom, 48 px high, with the menu and the
grouped window list in the center zone, 24 px icons in that zone, no window
titles on the buttons, the Tux start icon and a two-line clock.

The panel height matters for the theme: the window list buttons are 38 px plus
a 3 px line under them, so a lower panel cuts off the focused/open lines.
"""

import ast
import json
import subprocess
import sys
from pathlib import Path

SCHEMA = "org.cinnamon"
KEYS = ("panels-enabled", "panels-height", "panel-zone-icon-sizes", "enabled-applets")
PANEL_HEIGHT = 48
CENTER_ICON_SIZE = 24
CLOCK_FORMAT = "%H:%M\n%d/%m/%Y"
MENU = "menu@cinnamon.org"
WINDOW_LIST = "grouped-window-list@cinnamon.org"
# window lists that would sit next to the grouped one
OTHER_WINDOW_LISTS = ("window-list@cinnamon.org",)

SPICES = Path.home() / ".config/cinnamon/spices"
BACKUP = Path.home() / ".local/share/cinnamon-theme-dco/panel-backup.json"


def gget(key: str):
    out = subprocess.run(["gsettings", "get", SCHEMA, key],
                         check=True, capture_output=True, text=True).stdout.strip()
    if out.startswith("@as "):  # empty typed array
        out = out[4:]
    return ast.literal_eval(out)


def gset(key: str, value) -> None:
    if isinstance(value, list):
        text = "[" + ", ".join(gvariant_str(v) for v in value) + "]"
    else:
        text = gvariant_str(value)
    subprocess.run(["gsettings", "set", SCHEMA, key, text], check=True)


def gvariant_str(value: str) -> str:
    return "'" + value.replace("\\", "\\\\").replace("'", "\\'") + "'"


def set_applet_values(uuid: str, instance: str, values: dict) -> None:
    """Writes values into an applet's settings file. When the file does not exist
    yet, Cinnamon fills in the rest from the applet's schema and keeps these."""
    path = SPICES / uuid / f"{instance}.json"
    data = json.loads(path.read_text()) if path.exists() else {}
    for key, value in values.items():
        data.setdefault(key, {})["value"] = value
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=4))


def per_panel(entries: list[str], panel: str, value: str) -> list[str]:
    """Sets 'panel:value' in a list of 'panel:value' entries."""
    kept = [e for e in entries if e.split(":", 1)[0] != panel]
    return kept + [f"{panel}:{value}"]


def setup(start_icon: str) -> None:
    current = {key: gget(key) for key in KEYS}
    if not BACKUP.exists():
        BACKUP.parent.mkdir(parents=True, exist_ok=True)
        BACKUP.write_text(json.dumps(current, indent=2))
        print(f"The previous panel layout is saved in {BACKUP}")

    panels = current["panels-enabled"]
    if not panels:
        sys.exit("No Cinnamon panel found; add one and run again.")
    # panels-enabled: 'panelId:monitor:position'
    panel_id, monitor, _ = panels[0].split(":")
    panel = f"panel{panel_id}"
    panels[0] = f"{panel_id}:{monitor}:bottom"
    gset("panels-enabled", panels)
    gset("panels-height", per_panel(current["panels-height"], panel_id, str(PANEL_HEIGHT)))

    sizes = json.loads(current["panel-zone-icon-sizes"])
    zone = next((z for z in sizes if str(z.get("panelId")) == panel_id), None)
    if zone is None:
        zone = {"panelId": int(panel_id), "left": 0, "center": 0, "right": 0}
        sizes.append(zone)
    zone["center"] = CENTER_ICON_SIZE
    gset("panel-zone-icon-sizes", json.dumps(sizes, separators=(", ", ": ")))

    # enabled-applets: 'panelN:zone:order:uuid:instanceId'
    applets = [a.split(":") for a in current["enabled-applets"]]
    next_id = max((int(a[4]) for a in applets if a[4].isdigit()), default=0) + 1

    def take(uuid: str) -> list[str]:
        nonlocal next_id
        found = next((a for a in applets if a[3] == uuid and a[0] == panel), None)
        found = found or next((a for a in applets if a[3] == uuid), None)
        if found is None:
            found = [panel, "center", "0", uuid, str(next_id)]
            next_id += 1
        else:
            applets.remove(found)
        return found

    menu, window_list = take(MENU), take(WINDOW_LIST)
    applets = [a for a in applets if not (a[3] in OTHER_WINDOW_LISTS and a[0] == panel)]
    # menu first, the window list next, whatever else was in the center after them
    rest = sorted((a for a in applets if a[0] == panel and a[1] == "center"), key=lambda a: int(a[2]))
    for order, applet in enumerate([menu, window_list] + rest):
        applet[0], applet[1], applet[2] = panel, "center", str(order)
    applets += [menu, window_list]
    gset("enabled-applets", [":".join(a) for a in applets])

    set_applet_values(MENU, menu[4], {"menu-custom": True, "menu-icon": start_icon, "menu-label": ""})
    set_applet_values(WINDOW_LIST, window_list[4], {"title-display": 1})
    for clock in (a for a in applets if a[3] == "calendar@cinnamon.org"):
        set_applet_values(clock[3], clock[4], {"use-custom-format": True, "custom-format": CLOCK_FORMAT})

    print("Panel set up.")


def restore() -> None:
    if not BACKUP.exists():
        print("No saved panel layout; the panel was left as it is.")
        return
    saved = json.loads(BACKUP.read_text())
    for key in KEYS:
        if key in saved:
            gset(key, saved[key])
    BACKUP.unlink()
    print("Previous panel layout restored.")


if __name__ == "__main__":
    if sys.argv[1:] == ["--restore"]:
        restore()
    elif len(sys.argv) == 2:
        setup(sys.argv[1])
    else:
        sys.exit(__doc__)

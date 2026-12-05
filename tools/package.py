#!/usr/bin/env python3
"""Build the DCO theme as a package for Linux: deb, rpm, arch or tar.

    python3 tools/package.py deb|rpm|arch|tar|all

The files are staged once in build/stage, laid out as they are installed
(`/usr/share/themes/DCO`, `/usr/share/icons/Slot-Light-Icons`...), and each
format is made from that tree into dist/. Only the standard library is used,
plus the tools of each format (dpkg-deb, rpmbuild, zstd, tar).
"""

import argparse
import gzip
import os
import shutil
import subprocess
import sys
import tarfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
STAGE = BUILD / "stage"
DIST = ROOT / "dist"

NAME = "dco-cinnamon-theme"
SUMMARY = "DCO, a Windows 11 dark style theme for Cinnamon, with Slot-Light-Icons"
DESCRIPTION = (
    "Dark theme for the Cinnamon desktop with the panel and the menus in the style of "
    "Windows 11, the Slot-Light-Icons icon pack and a start menu applet that opens "
    "centered. Run dco-theme-setup after installing."
)
URL = "https://github.com/dcotecnologia/cinnamon-theme-dco"
MAINTAINER = "DCO Tecnologia <noreply@users.noreply.github.com>"

THEME_ITEMS = (
    "cinnamon",
    "gtk-2.0",
    "gtk-3.0",
    "gtk-4.0",
    "libadwaita-1.5",
    "libadwaita-1.7",
    "metacity-1",
    "openbox-3",
    "xfwm4",
    "index.theme",
)


def version() -> str:
    return (ROOT / "VERSION").read_text().strip()


def stage() -> Path:
    """Lay the files out as they are installed, in build/stage."""
    if STAGE.exists():
        shutil.rmtree(STAGE)
    themes = STAGE / "usr/share/themes/DCO"
    themes.mkdir(parents=True)
    for item in THEME_ITEMS:
        src = ROOT / item
        if src.is_dir():
            shutil.copytree(src, themes / item, symlinks=True)
        else:
            shutil.copy2(src, themes / item)

    for pack in ("Slot-Light-Icons", "Slot-Light-Win11-Icons"):
        shutil.copytree(ROOT / "icons" / pack, STAGE / "usr/share/icons" / pack, symlinks=True)

    share = STAGE / "usr/share/cinnamon-theme-dco"
    shutil.copytree(ROOT / "applets", share / "applets", symlinks=True)
    shutil.copytree(ROOT / "assets", share / "assets")
    shutil.copy2(ROOT / "README.md", share / "README.md")
    shutil.copy2(ROOT / "tools/setup_panel.py", share / "setup_panel.py")

    # the license and the notices of the third-party works travel with the package
    licenses = STAGE / "usr/share/licenses" / NAME
    licenses.mkdir(parents=True)
    for name in ("LICENSE", "THIRD_PARTY_NOTICES.md"):
        shutil.copy2(ROOT / name, licenses / name)
    for pack in ("Slot-Light-Icons", "Slot-Light-Win11-Icons"):
        shutil.copy2(ROOT / "icons" / pack / "NOTICE.md", licenses / f"NOTICE-{pack}.md")

    bindir = STAGE / "usr/bin"
    bindir.mkdir(parents=True)
    shutil.copy2(ROOT / "packaging/dco-theme-setup", bindir / "dco-theme-setup")
    (bindir / "dco-theme-setup").chmod(0o755)

    # directories 755, files 644, executables 755
    for path in STAGE.rglob("*"):
        if path.is_symlink():
            continue
        if path.is_dir():
            path.chmod(0o755)
        else:
            path.chmod(0o755 if path.stat().st_mode & 0o111 else 0o644)
    return STAGE


def tree_size_kb() -> int:
    total = sum(p.stat().st_size for p in STAGE.rglob("*") if p.is_file() and not p.is_symlink())
    return total // 1024


def run(cmd: list[str], **kwargs) -> None:
    print("+", " ".join(str(c) for c in cmd))
    subprocess.run(cmd, check=True, **kwargs)


def build_tar() -> Path:
    out = DIST / f"{NAME}-{version()}.tar.gz"
    with tarfile.open(out, "w:gz") as tar:
        tar.add(STAGE, arcname=f"{NAME}-{version()}", filter=_root_owner)
    return out


def _root_owner(info: tarfile.TarInfo) -> tarfile.TarInfo:
    info.uid = info.gid = 0
    info.uname = info.gname = "root"
    return info


def build_deb() -> Path:
    if not shutil.which("dpkg-deb"):
        sys.exit("dpkg-deb not found (install dpkg)")
    deb = BUILD / "deb"
    if deb.exists():
        shutil.rmtree(deb)
    shutil.copytree(STAGE, deb, symlinks=True)
    doc = deb / "usr/share/doc" / NAME
    doc.mkdir(parents=True)
    shutil.copy2(ROOT / "THIRD_PARTY_NOTICES.md", doc / "copyright")
    control = deb / "DEBIAN"
    control.mkdir()
    (control / "control").write_text(
        f"""Package: {NAME}
Version: {version()}
Section: x11
Priority: optional
Architecture: all
Depends: cinnamon
Installed-Size: {tree_size_kb()}
Maintainer: {MAINTAINER}
Homepage: {URL}
Description: {SUMMARY}
 {DESCRIPTION}
"""
    )
    out = DIST / f"{NAME}_{version()}_all.deb"
    run(["dpkg-deb", "--root-owner-group", "-Zgzip", "--build", str(deb), str(out)])
    return out


def build_rpm() -> Path:
    if not shutil.which("rpmbuild"):
        sys.exit("rpmbuild not found (install rpm / rpm-build)")
    top = BUILD / "rpm"
    if top.exists():
        shutil.rmtree(top)
    for sub in ("SPECS", "BUILD", "RPMS"):
        (top / sub).mkdir(parents=True)
    spec = top / "SPECS" / f"{NAME}.spec"
    spec.write_text(
        f"""%global debug_package %{{nil}}
%define _build_id_links none
%define __os_install_post %{{nil}}

Name:           {NAME}
Version:        {version().replace("-", "~")}
Release:        1
Summary:        {SUMMARY}
License:        GPL-3.0-only
URL:            {URL}
BuildArch:      noarch
Requires:       cinnamon

%description
{DESCRIPTION}

%install
mkdir -p %{{buildroot}}
cp -a {STAGE}/. %{{buildroot}}/

%files
/usr/share/themes/DCO
/usr/share/icons/Slot-Light-Icons
/usr/share/icons/Slot-Light-Win11-Icons
/usr/share/cinnamon-theme-dco
/usr/share/licenses/dco-cinnamon-theme
/usr/bin/dco-theme-setup
"""
    )
    run(["rpmbuild", "-bb", "--define", f"_topdir {top}", str(spec)])
    built = next((top / "RPMS").rglob("*.rpm"))
    out = DIST / built.name
    shutil.copy2(built, out)
    return out


def build_arch() -> Path:
    if not shutil.which("zstd"):
        sys.exit("zstd not found")
    now = int(time.time())
    pkginfo = "\n".join(
        [
            f"pkgname = {NAME}",
            f"pkgbase = {NAME}",
            f"pkgver = {version()}-1",
            f"pkgdesc = {SUMMARY}",
            f"url = {URL}",
            f"builddate = {now}",
            "packager = DCO Tecnologia",
            f"size = {tree_size_kb() * 1024}",
            "arch = any",
            "license = GPL3",
            "depend = cinnamon",
            "",
        ]
    )
    tar_path = BUILD / f"{NAME}.pkg.tar"
    with tarfile.open(tar_path, "w") as tar:
        data = pkginfo.encode()
        info = tarfile.TarInfo(".PKGINFO")
        info.size, info.mtime, info.mode = len(data), now, 0o644
        info.uname = info.gname = "root"
        import io

        tar.addfile(info, io.BytesIO(data))
        for entry in sorted(STAGE.iterdir()):
            tar.add(entry, arcname=entry.name, filter=_root_owner)
    out = DIST / f"{NAME}-{version()}-1-any.pkg.tar.zst"
    run(["zstd", "-T0", "-10", "-f", str(tar_path), "-o", str(out)])
    tar_path.unlink()
    return out


FORMATS = {"tar": build_tar, "deb": build_deb, "rpm": build_rpm, "arch": build_arch}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("format", choices=[*FORMATS, "all"])
    args = parser.parse_args()
    DIST.mkdir(exist_ok=True)
    BUILD.mkdir(exist_ok=True)
    stage()
    wanted = FORMATS if args.format == "all" else {args.format: FORMATS[args.format]}
    for name, build in wanted.items():
        out = build()
        print(f"{name}: {out} ({out.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()

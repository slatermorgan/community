#!/usr/bin/env bash
# Copy the TalonWoW addon into the WoW Forever AddOns folder (Steam/Proton).
# Re-run after every `git pull` to update. Override the target with:
#   ADDONS_DIR="/other/AddOns" ./install.sh
set -euo pipefail

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/TalonWoW"
ADDONS_DIR="${ADDONS_DIR:-/home/morgan/.steam/steam/steamapps/compatdata/3532208457/pfx/drive_c/Program Files (x86)/World of Warcraft/_forever_/Interface/AddOns}"

if [[ ! -f "$SRC/TalonWoW.toc" ]]; then
    echo "error: $SRC/TalonWoW.toc not found" >&2
    exit 1
fi
if [[ ! -d "$ADDONS_DIR" ]]; then
    echo "error: AddOns folder not found: $ADDONS_DIR" >&2
    exit 1
fi

# A copy rather than a symlink: symlinks out of a Proton prefix can fail to load.
rm -rf "${ADDONS_DIR:?}/TalonWoW"
cp -r "$SRC" "$ADDONS_DIR/TalonWoW"

echo "Installed TalonWoW to: $ADDONS_DIR/TalonWoW"
echo "In game: /reload (or restart), then /talon setup once."

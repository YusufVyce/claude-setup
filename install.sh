#!/usr/bin/env bash
# Mac kurulumu: git clone sonrası repo klasöründe  ->  bash install.sh
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"; DST="$HOME/.claude"; mkdir -p "$DST/plugins/marketplaces"
[ -f "$DST/settings.json" ] && cp "$DST/settings.json" "$DST/settings.json.bak-$(date +%s)"
for d in skills agents hooks local-mods dev-mods ponytail-modes; do mkdir -p "$DST/$d"; cp -R "$SRC/$d/." "$DST/$d/"; done
cp -R "$SRC/plugins/local-vfx" "$DST/plugins/"
cp -R "$SRC/plugins/marketplaces/local-desktop-app-uploads" "$DST/plugins/marketplaces/"
sed "s#__HOME__#$HOME#g" "$SRC/settings.template.json" > "$DST/settings.json"
chmod +x "$DST"/skills/impeccable/scripts/* 2>/dev/null || true
echo "Tamam. Claude'u yeniden başlat; marketplace pluginleri (caveman, ponytail, lihfolk, rea...) ilk açılışta GitHub'dan iner."
echo "Giriş (login) ve MCP bağlantıları (Blender, Roblox Studio vb.) Mac'te ayrıca kurulmalı."
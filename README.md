# claude-setup

Windows PC'deki `~/.claude` yapılandırması (skills, agents, hooks, yerel pluginler/theme modları, settings).

**Mac'e kurulum:** `git clone <repo> && cd claude-setup && bash install.sh`

- `settings.template.json` -> Mac'te `~/.claude/settings.json` olur (Windows-only hook'lar çıkarıldı, yollar `$HOME` yapıldı).
- `settings.windows.json` = orijinal, sadece referans.
- Marketplace pluginleri (caveman, ponytail, lihfolk, voltagent, gamedev, unslop, rea) repoda yok; `enabledPlugins` sayesinde GitHub'dan otomatik iner.
- Yerel pluginler repoda: `local-mods` (galaxy-warp/clawd tema), `plugins/local-vfx`, `plugins/marketplaces/local-desktop-app-uploads` (taste-skill, rxz-roblox-skills).
- `skills/rea` repoda yok (rea plugini aynısını indirir). `.git`, `.trash`, `node_modules` hariç.
- Dahil DEĞİL (gizli): `.credentials.json`, `.claude.json`, history, projects, sessions.
- Mac'te ayrıca: Claude girişi, MCP'ler (Blender, Roblox Studio, KiCad/konnect, FL Studio), Windows yollu hook'lar.

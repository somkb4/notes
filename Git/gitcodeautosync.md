
### 1. Create the sync script inside the project folder


```
printf '%s\n' '#!/usr/bin/env bash
set -e

REPO_DIR="$HOME/Documents/Notes/cloudsec-notes"
cd "$REPO_DIR"

git pull --rebase --autostash origin main || true

if [[ -n "$(git status --porcelain)" ]]; then
  git add -A
  git commit -m "Auto-sync notes: $(date +%Y-%m-%d_%H:%M)"
  git push origin main
fi' > ~/Documents/Notes/cloudsec-notes/sync.sh

chmod +x ~/Documents/Notes/cloudsec-notes/sync.sh
```

**Verify if above script was written cleanly**
```
cat ~/Documents/Notes/cloudsec-notes/sync.sh
```

### 2. Create systemd service and 12-hour/boot timer
```
mkdir -p ~/.config/systemd/user

printf '%s\n' '[Unit]
Description=Auto-sync CloudSec Notes to GitHub
After=network-online.target

[Service]
Type=oneshot
ExecStart=%h/Documents/Notes/cloudsec-notes/sync.sh' > ~/.config/systemd/user/cloudsec-sync.service

printf '%s\n' '[Unit]
Description=Sync CloudSec Notes on boot and every 12 hours

[Timer]
OnBootSec=3min
OnUnitActiveSec=12h
Persistent=true

[Install]
WantedBy=timers.target' > ~/.config/systemd/user/cloudsec-sync.timer
```

**Verify both .service and .timer are created**
```
ls ~/.config/systemd/user/cloudsec-sync.*
```

### 3. Enable, start, and test the time
```
systemctl --user daemon-reload
systemctl --user enable --now cloudsec-sync.timer
systemctl --user start cloudsec-sync.service
```
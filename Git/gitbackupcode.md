----
title: Back up code automaticlly to git repo
----

### 1.  Install git
   ```bash
   sudo pacman -S git github-cli
   ```
### 2. Configure git
```bash
git config --global user.name "username"
git config --global user.email "github_email"
```

### 3. Login to github
```bash
git auth login
```
Choose:
- Github.com
- HTTPS
- Login with a web browser
- Complete authentication in browser

**Verify authentication setup**
```bash
gh auth status
```

### 4. Push local code git repo
Go to project location:
```
cd ~/work/testautomation/cloudsec-notes
```
Initalize git:
```bash
git init
git branch -M main
```
Create first commit:
```bash
git add .
git commit -m "initial commit"
``` 
Create a private GitHub repository and push:
```bash
gh repo create cloudsec-repo --private --source=. --remote=origin --push
```
Verify
```
git status
```
### 5. Enable push code every 2 hours
We can use systemmd user timer

Create backup script
```bash
mkdir -p ~/.local/bin
```

Open:
```bash
nano ~/.local/bin/som-kb-backup
```

Paste:
```bash
#!/bin/bash

set -euo pipefail

cd "$HOME/Documents/cloudsec-notes-kb"

# Stage all project changes
git add -A

# Exit if nothing changed
if git diff --cached --quiet; then
    exit 0
fi

# Create backup commit
git commit -m "Auto backup: $(date '+%Y-%m-%d %H:%M:%S')"

# Push to GitHub
git push origin main
```

Make it executable
```
chmod +x ~/.local/bin/cloudsec-notes-backup
```

### 6. Create automatic timer
Create the service:
```
mkdir -p ~/.config/systemd/user
```
Open

```bash
nano ~/.config/systemd/user/cloudsec-notes-kb-backup.service
```
Paste:
```bash
[Unit]
Description=Backup DevNotes to GitHub

[Service]
Type=oneshot
ExecStart=%h/.local/bin/som-kb-backup
```
Create the timer
```bash
nano ~/.config/systemd/user/som-kb-backup.timer
```
Paste
```bash
[Unit]
Description=Run DevNotes GitHub backup every 2 hours

[Timer]
OnBootSec=10min
OnUnitActiveSec=2h
Unit=cloudsec-notes-backup.service

[Install]
WantedBy=timers.target
```
### 7. Activate automatic backups
Run
```bash
systemctl --user daemon-reload

systemctl --user enable --now cloudsec-notes-backup.timer
```
Check if service is running
```
systemctl --user status cloudsec-notes-backup.timer
```

### 8. Test backup  manually
Run
```
~/.local/bin/cloudsec-notes-backup
```
Check latest backup
```
git log --oneline -5
```
Check backup logs
```bash
journalctl --user -u som-kb-backup.service
```


Test if SSH key is working
### 9. Test SSH URL
```bash
ssh -T git@github.com
```

### 10. Generate and add SSH key ( only if above failed )
ssh-keygen -t ed25519 -C "your-email@example.com"
cat ~/.ssh/id_ed25519.pub


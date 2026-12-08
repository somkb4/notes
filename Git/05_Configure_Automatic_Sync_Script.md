---
title: Configure Automatic Sync Script
---
Automate sync with systemd.

### Create sync.sh

Go to project folder and create sync.sh file
```shell
nano sync.sh
```

Add below code in sync.sh file
```shell
#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
git pull --rebase --autostash origin main || true
if [[ -n "$(git status --porcelain)" ]]; then
  git add -A
  git commit -m "Auto-sync notes: $(date +%Y-%m-%d_%H:%M)"
  git push origin main
fi
```

**Script explanation**

|Command|Purpose|
|---|---|
|`set -euo pipefail`|Stops execution when an error occurs or an unset variable is used|
|`cd "$(dirname "$0")"`|Moves to the script's directory|
|`git pull --rebase --autostash origin main`|Retrieves remote changes before pushing|
|`git status --porcelain`|Checks whether files have changed|
|`git add -A`|Stages new, modified, and deleted files|
|`git commit`|Creates a timestamped commit|
|`git push origin main`|Pushes changes to GitHub|

### Make sync.sh executable
```shell
chmod +x sync.sh
```

#### Verify permission of sync.sh
```shell
ls -la sync.sh
```

Expected output:
```text
-rwxr-xr-x
```

### Test the script manually
In the project folder:
```bash
./sync.sh
```

### Create systemd service and schedule automatic sync
A systemd service defines what should execute. A systemd timer determines when it should execute.

#### 1. Create systemd user directory
```shell
mkdir -p ~/.config/systemd/user
```

#### 2. Create the systemd service
```shell
nano ~/.config/systemd/user/cloudsec-sync.service
```

Add:
```ini
[Unit]
Description=Auto-sync CloudSec Notes to GitHub
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
ExecStart=/usr/bin/bash /home/username/Documents/Notes/cloudsec-notes/sync.sh
```
Replace `/home/username` with your actual home directory.

### Verify service configuration
```shell
cat ~/.config/systemd/user/cloudsec-sync.service
```
Check that `ExecStart` points to the correct `sync.sh` location.

### Reload systemd
```bash
systemctl --user daemon-reload
```

### Test the service manually
```shell
# Start service
systemctl --user start cloudsec-sync.service

# Check status
systemctl --user status cloudsec-sync.service --no-pager
```

Expected successful result:
```text
Active: inactive (dead)
Process: ... ExecStart=... (code=exited, status=0/SUCCESS)
```

### Check systemd logs:
```shell
journalctl --user -u cloudsec-sync.service -n 50 --no-pager
```

### Create systemd timer
```shell
nano ~/.config/systemd/user/cloudsec-sync.timer
```

Add:
```ini
[Unit]
Description=Run CloudSec Notes GitHub Sync Periodically

[Timer]
OnBootSec=2min
OnUnitActiveSec=5min
Persistent=true

[Install]
WantedBy=timers.target
```

### Reload systemd
```bash
systemctl --user daemon-reload
```

### Verify timer
Last active timers:
```shell
systemctl --user list-timers
```

Check timer status:
```shell
systemctl --user status cloudsec-sync.timer --no-pager
```

Expected output:
```text
Active: active (waiting)
```

### Test automatic synchronization
Make a change inside the project directory, for example:
```bash
echo "Testing automatic GitHub sync" >> test-sync.txt
```

Wait for the next timer execution.

Check the latest commit:

```bash
git log --oneline -5
```

Check systemd logs:

```bash
journalctl --user -u cloudsec-sync.service -n 20 --no-pager
```

Verify that `test-sync.txt` is present in your GitHub repository.

Remove the test file if it is no longer needed:

```bash
rm test-sync.txt
```

The next timer execution should commit and push the deletion.

### Restore Backup on a New Machine
```shell
git clone git@github.com:YOUR_GITHUB_USERNAME/cloudsec-notes.git ~/Documents/Notes/cloudsec-notes
```


---
title: Setup Auto Sync
---

### 1. Go to exact folder or the projecct


```shell
cd Documents/Notes/cloudsec-notes/
```

### 2. Create sync.sh


```shell
printf '%s\n' '#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
git pull --rebase --autostash origin main || true
if [[ -n "$(git status --porcelain)" ]]; then
  git add -A
  git commit -m "Auto-sync notes: $(date +%Y-%m-%d_%H:%M)"
  git push origin main
fi' > sync.sh

chmod +x sync.sh
```

**Verify if sync.sh is  created, and has execute permissions**
```shell
ls -la sync.sh
```

example:
```shell
~/Documents/NOTES/cloudsec-notes main*  
❯ ls -la sync.sh  
.rwxr-xr-x 242 usr 29 Nov 16:24  sync.sh  
  
~/Documents/NOTES/cloudsec-notes main*  
❯
```



### 3. Point the systemd service to the exact current directory
```shell
printf '%s\n' "[Unit]
Description=Auto-sync CloudSec Notes to GitHub
After=network-online.target

[Service]
Type=oneshot
ExecStart=/usr/bin/bash $PWD/sync.sh" > ~/.config/systemd/user/cloudsec-sync.service

systemctl --user daemon-reload
```


**Verify if systemd service is pointed to the correct folder path**
```shell
cat ~/.config/systemd/user/cloudsec-sync.service
```
example:
```shell
~/Documents/NOTES/cloudsec-notes main*  
❯ cat ~/.config/systemd/user/cloudsec-sync.service  
[Unit]  
Description=Auto-sync CloudSec Notes to GitHub  
After=network-online.target  
  
[Service]  
Type=oneshot  
ExecStart=/usr/bin/bash /home/usr/Documents/NOTES/cloudsec-notes/sync.sh
```
### 4. Test the service

```shell
systemctl --user start cloudsec-sync.service
systemctl --user status cloudsec-sync.service --no-pager
```


**Output should have:**
status=0/SUCCESS

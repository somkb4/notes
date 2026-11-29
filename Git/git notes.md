### Check if git is installed
```shell
git --version
```

Install  git
```

```
### 1. Login to github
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

### 2. Create code backup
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
Or if repo already exists
check existing repos
```bash
git remote -v
```
if no repo exits run:
```bash
gh repo set-default YOUR_GITHUB_USERNAME/cloudsec-notes
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/cloudsec-notes.git
```

if origin already exists
```
git remote set-url origin https://github.com/YOUR_GITHUB_USERNAME/som-kb.git
```
Push your project
```
git add .
git commit -m "Backup DevNotes"
git branch -M main
git push -u origin main
```

Verify
```
git status
```

---------------------------

---
title: Setup Auto Sync
---

### 1. Go to exact folder or the project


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

Output:
Check for permission -rwxr-xr-x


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
Output:
Check for ExecStart is pointed to folder path
ExecStart=/usr/bin/bash /home/usr/Documents/NOTES/cloudsec-notes/sync.sh

### 4. Test the service

```shell
systemctl --user start cloudsec-sync.service
systemctl --user status cloudsec-sync.service --no-pager
```


**Output should have:**
status=0/SUCCESS
Finished Auto-sync notes to GitHub

-------------------
----
title: Back up code automatically to git 
----

### Check if Git is installed
```shell
git --version
```

###   Install git
   ```bash
   sudo pacman -S git github-cli
   ```
###  Configure git
```bash
git config --global user.name "username"
git config --global user.email "github_email"
```


### Check for existing SSH keys
```shell
ls -al ~/.ssh
# Lists the files in .ssh directory
```
Output:
id_ed255519
id_ed25519.pub

### Login to github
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

```

Test if SSH key is working
### 9. Test SSH URL
```bash
ssh -T git@github.com
```

### 10. Generate and add SSH key ( only if above failed )
ssh-keygen -t ed25519 -C "your-email@example.com"
cat ~/.ssh/id_ed25519.pub


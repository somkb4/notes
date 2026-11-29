---
title: Configure Automatic Sync Script
---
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
 git commit -m "Auto-sync notes: $(date +%Y-%m-%d>  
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
-rwxr-xr-x

### Test the script manualy
In the project folder:
```
./sync.sh
```
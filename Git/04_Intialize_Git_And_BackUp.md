---
title: Initialize Git and Backup a Project
---
### Initialize the Git
```shell
git init
```

### Create .gitignore
Create `.gitignore` **before** staging files so secrets and build artifacts are never tracked:
```shell
nano .gitignore
```

Add below in git ignore
```shell
# Environment files and secrets
.env
.env.*
!.env.example
*.pem
*.key
secrets/
credentials/

# Logs
*.log

# Python
__pycache__/
*.py[cod]
.venv/
venv/

# Node.js
node_modules/

# IDE & OS
.idea/
.vscode/
.DS_Store
Thumbs.db

```

### Stage and Commit
```shell
git add .
git status
git commit -m "Initial commit"
```

### Create Private GitHub Repo and Push
```shell
gh repo create cloudsec-notes --private --source=. --remote=origin

```

#### Verify if remote uses SSH
```shell
git remove -v
```
If it shows an `https://` URL, switch it to SSH:
#### 
```shell
git remote set-url origin git@github.com:YOUR_GITHUB_USERNAME/cloudsec-notes.git
```

#### Push to GitHub
```shell
git push -u origin main
```

#### Verify Backup
```shell
git status
git log --oneline -5
gh repo view --web
```
----
title: Git workflow or setup in local
----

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

### 4. Create code backup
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
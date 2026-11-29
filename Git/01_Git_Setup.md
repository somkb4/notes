---
title: Install Git and GitHub CLI
---
###  Check if Git is installed
```shell
git --version
#(or)
gh --version
```

---------------------------------------
### Install Git

**Arch**:
```shell
sudo pacman -Syu
sudo pacman -S git github-cli
```
**Debian:**
```shell
sudo apt update
sudo apt install git gh
```
**Fedora:**
```shell
sudo dnf install git gh
```
-----------------------------------
###  Configure Git Identity

```shell
# Configure git username and emai
git config --global user.name "username"
git config --global user.email "email"

# Set default branch as main (Optional)
git config --global init.defaultBranch main

# Set default editor as nano
git config --global core.editor "nano"

```

### Verify Configuration
```shell
git config --global --list
```

**Expected Output:**
```shell
user.name=username  
user.email=user@email.com  
credential.https://github.com.helper=  
credential.https://github.com.helper=!/usr/bin/gh auth git-credential  
credential.https://gist.github.com.helper=  
credential.https://gist.github.com.helper=!/usr/bin/gh auth git-credential  
init.defaultbranch=main  
core.editor=nano
```


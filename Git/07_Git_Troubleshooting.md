---
title: Troubleshooting
---
### Issue 1: SSH Permission denied (publickey)

Error:

```text
Permission denied (publickey).
```

Check loaded SSH keys:

```bash
ssh-add -l
```

If no keys are loaded:

```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
```

Test again:

```bash
ssh -T git@github.com
```

Also verify that your public key is registered with GitHub.

### Issue 2: GitHub CLI authentication failed

Check:

```bash
gh auth status
```

Authenticate again:

```bash
gh auth login
```

### Issue 3: Remote origin already exists

Error:

```text
error: remote origin already exists.
```

Check:

```bash
git remote -v
```

Update the existing remote:

```bash
git remote set-url origin git@github.com:YOUR_GITHUB_USERNAME/cloudsec-notes.git
```

### Issue 4: Push rejected

Error:

```text
! [rejected] main -> main (fetch first)
```

Retrieve remote changes:

```bash
git pull --rebase origin main
```

Resolve any conflicts, then:

```bash
git push origin main
```

Do not use force push unless you understand the impact on remote history.

### Issue 5: Git reports nothing to commit

Output:

```text
nothing to commit, working tree clean
```

This is normal. It means Git has no uncommitted changes.

### Issue 6: systemd service failed

Check:

```bash
systemctl --user status cloudsec-sync.service
```

Read the logs:

```bash
journalctl --user -u cloudsec-sync.service -n 50 --no-pager
```

Check the script path:

```bash
ls -la ~/Documents/Notes/cloudsec-notes/sync.sh
```

Check the service configuration:

```bash
cat ~/.config/systemd/user/cloudsec-sync.service
```

### Issue 7: systemd timer is not running

Check:

```bash
systemctl --user status cloudsec-sync.timer
```

Enable it again:

```bash
systemctl --user enable --now cloudsec-sync.timer
```

Verify:

```bash
systemctl --user list-timers
```

### Issue 8: SSH key is not available after reboot

The SSH agent may not have your key loaded after reboot.

Start the agent:

```bash
eval "$(ssh-agent -s)"
```

Load your key:

```bash
ssh-add ~/.ssh/id_ed25519
```

Test:

```bash
ssh -T git@github.com
```

For unattended systemd operation, ensure SSH key loading and passphrase handling are configured appropriately.

### Issue 9: GitHub repository contains sensitive information

If you accidentally committed credentials:

1. Revoke or rotate the exposed credentials immediately.
    
2. Remove sensitive files from the current repository state.
    
3. If necessary, clean the Git history.
    
4. Review any remote copies or clones that may contain the information.
    

Simply adding a file to `.gitignore` does not remove previously committed secrets.
------------------------------------------------------
#### SSH Permission denied (publickey)
Error: Permission denied
Check loaded SSH keys:
```shell
ssh-add -l
```

#### 
```bash
git remote set-url origin git@github.com:YOUR_GITHUB_USERNAME/cloudsec-notes.git
```

#### Issue 4: Push rejected

Error:

```text
! [rejected] main -> main (fetch first)
```

Retrieve remote changes:

```bash
git pull --rebase origin main
```

Resolve any conflicts, then:

```bash
git push origin main
```

Do not use force push unless you understand the impact on remote history.

#### Issue 5: Git reports nothing to commit

Output:

```text
nothing to commit, working tree clean
```

This is normal. It means Git has no uncommitted changes.

### Issue 6: systemd service failed

Check:

```bash
systemctl --user status cloudsec-sync.service
```

Read the logs:

```bash
journalctl --user -u cloudsec-sync.service -n 50 --no-pager
```

Check the script path:

```bash
ls -la ~/Documents/Notes/cloudsec-notes/sync.sh
```

Check the service configuration:

```bash
cat ~/.config/systemd/user/cloudsec-sync.service
```

### Issue 7: systemd timer is not running

Check:

```bash
systemctl --user status cloudsec-sync.timer
```

Enable it again:

```bash
systemctl --user enable --now cloudsec-sync.timer
```

Verify:

```bash
systemctl --user list-timers
```

### Issue 8: SSH key is not available after reboot

The SSH agent may not have your key loaded after reboot.

Start the agent:

```bash
eval "$(ssh-agent -s)"
```

Load your key:

```bash
ssh-add ~/.ssh/id_ed25519
```

Test:

```bash
ssh -T git@github.com
```

For unattended systemd operation, ensure SSH key loading and passphrase handling are configured appropriately.

### Issue 9: GitHub repository contains sensitive information

If you accidentally committed credentials:

1. Revoke or rotate the exposed credentials immediately.
2. Remove sensitive files from the current repository state.
3. If necessary, clean the Git history.
4. Review any remote copies or clones that may contain the information.
    

Simply adding a file to `.gitignore` does not remove previously committed secrets.
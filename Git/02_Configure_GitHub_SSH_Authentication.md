---
title: Configure GitHub SSH Authentication
---
### Check for existing SSH Authentication

SSH allows Git to communicate with GitHub without entering credentials on every push

```shell
ls -la ~/.ssh
```

Output should have:
- `id_ed25519` - This is SSH private key (never share or upload)
- `id_ed25519.pub` - Public SSH Key (safe to upload to GitHub)

### Generate an Ed25519 SSH key
If the SSH key does not exist, create it using below

```shell
ssh-keygen -t ed25519 -C "youremail@ts.com"
```

### Set permissions to SSH
```shell
chmod 700 ~/.ssh
chmod 600 ~/.ssh/id_ed25519
chmod 644 ~/.ssh/id_ed25519.pub
```

### Configure SSH to GitHub

- Create or edit `~/.ssh/config` file
```shell
nano ~/.ssh/config
```

- Add below code in ssh config file:
```text
Host github.com
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
    AddKeysToAgent yes
```
- Set permissions:
```bash
chmod 600 ~/.ssh/config
```

### Start the SSH Agent and Load the Key
```shell
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
ssh-add -l
```

### Add Public key to GitHub
Copy the output of:
```shell
cat ~/.ssh/id_ed25519.pub
```

1. Open GitHub Settings
2. Click New SSH Key
3. Add title
4. Set key type to Authentication Key
5. Paste the `.pub` key and click on Add

### Verify SSH Authentication
```shell
ssh -T git@github.com
```

Output:
```text
Hi YOUR_GITHUB_USERNAME! You've successfully authenticated, but GitHub does not provide shell access.
```

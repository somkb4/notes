---
title: Git Commands
---
| Category       | Command                                         | Purpose                                    |
| -------------- | ----------------------------------------------- | ------------------------------------------ |
| **Git**        | `git status`                                    | Check working tree status                  |
| **Git**        | `git add -A`                                    | Stage all new, modified, and deleted files |
| **Git**        | `git commit -m "msg"`                           | Commit staged changes                      |
| **Git**        | `git pull --rebase`                             | Fetch and rebase remote changes            |
| **Git**        | `git push`                                      | Push commits to upstream branch            |
| **Git**        | `git log --oneline -5`                          | View last 5 commits                        |
| **Git**        | `git remote -v`                                 | Show remote URLs                           |
| **GitHub CLI** | `gh auth status`                                | Verify CLI authentication                  |
| **GitHub CLI** | `gh repo view --web`                            | Open repo in browser                       |
| **SSH**        | `ssh-add -l`                                    | List keys loaded in agent                  |
| **SSH**        | `ssh -T git@github.com`                         | Test GitHub SSH connection                 |
| **systemd**    | `systemctl --user daemon-reload`                | Reload edited unit files                   |
| **systemd**    | `systemctl --user start cloudsec-sync.service`  | Trigger manual sync                        |
| **systemd**    | `systemctl --user list-timers`                  | Check active timers and next run           |
| **systemd**    | `journalctl --user -u cloudsec-sync.service -f` | Stream live sync logs                      |

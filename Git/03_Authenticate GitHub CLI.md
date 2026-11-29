---
title: Authenticate GitHub CLI
---

## Authenticate with GitHub
### Login to GitHub using CLI
```shell
gh auth login
```

Choose the following options:
- GitHub.com
- HTTPS
- Login with a web browser
- Copy the authentication code
- Complete authentication in browser
### Verify GitHub authentication
```shell
gh auth status
```

Response should show:
- GitHub username
- Active account: true
- Git operations protocol: HTTPS

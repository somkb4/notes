---
title: Command line
---

### To find which shell we are using type

```bash
echo $SHELL
```

### Root vs normal user

- User → normal account (limited permissions) --> $
- Root → admin (full control over system) --> #

When we install ubuntu, we can create a user like on top of root.

- User only has permissions to
  - Run programs
  - Create/delete files in home folder
  - Install apps with permission (sudo)
  - Cannot break system easily

- Root User (Ubuntu)
  - Root is the administrator account.

#### If we create a user as johndoe

Prompt for normal user is

```bash
johndoe@ubuntu:~$
```

Root user prompt is

```
root@ubuntu:~#
```

#### Normal vs root user in Cachyos

Normal user

```
johndoe@cachyos ~>
```

Root user

```
root@cachyos ~#
```

<b> Root has # and user has $</b>

### To enter root mode

```
sudo -i
```

### Exit root

```
exit
```

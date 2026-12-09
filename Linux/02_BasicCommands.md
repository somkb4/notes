---
title: Basic Commands
---
### To find which shell we are using type

```bash
echo $SHELL
```

###  Current user
```shell
whoami
```

### Machine name
```shell
hostname
```

### Current kernel version
```shell
uname -a
```

### Distro and version
```shell
cat /etc/os-release
```

### Documentation for any commands
```shell
# lists list commands
man ls

# list cp related commands 
man cp

```

### Quick help
```shell
ls -- help
```

### History of commands
```shell
history
```
### Root vs normal user

- User → normal account (limited permissions) --> $
- Root → admin (full control over system) --> #

When we install ubuntu, we can create a user on top of root.

- User only has permissions to
  - Run programs
  - Create/delete files in home folder
  - Install apps with permission (sudo)
  - Cannot break system easily

- Root User (Ubuntu)
  - Root is the administrator account.

#### If we create a user as johndoe

Prompt for normal user is

```text
johndoe@ubuntu:~$
```

Root user prompt is

```text
root@ubuntu:~#
```

#### Normal vs root user in Cachyos

Normal user

```text
johndoe@cachyos ~>
```

Root user

```text
root@cachyos ~#
```

**Root has `#` and user has `$`**

### To enter root mode

```bash
sudo -i
```

### Exit root

```bash
exit
```

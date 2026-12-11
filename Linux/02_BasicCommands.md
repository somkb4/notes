---
title: Basic Commands
---
### Kernel, shell, terminal

#### Find shell type
```bash
echo $SHELL
```
####  Shells installed
```shell
cat /etc/shells
```
#### Current kernel version
```shell
uname -a
```
#### Distro and version
```shell
cat /etc/os-release
```
####  Current user
```shell
whoami
```
#### Machine name
```shell
hostname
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

#### To enter root mode

```bash
sudo -i
```

#### Exit root

```bash
exit
```

### Help  commands
```shell
# full manual commands
man ls
```
### Short help
```shell
ls --help
```
### Quick help
```shell
ls -- help
```

### History of commands
```shell
history
```

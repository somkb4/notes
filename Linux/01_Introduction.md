---
title: Introduction
---
### Origin of Linux
- In 1991 Linus Torvalds, begins working on his own Operating System kernel later named as Linux
- An OS is a collection of: kernel, tools, files, programs
- Linus Torvals created Linux kernel in 1991
- Linux is an open source OS. Open source means anyone can access the source code, modify it, customize it and distribute it to public

### Linux vs Windows

#### Linux:

- Linux is an open source kernel
- Anyone can inspect, modify and redistribute the Linux kernel's
- Linux GUI is more customizable through Desktop Environment (KDE, GNOME)
- Linux uses package managers to handle installation, remove and update packages
- Most of applications that run on Linux are also open source
  - Apps like Firefox, LibreOffice, Docker, Git are open source
  - Some proprietary apps like Google Chrome, Spotify, Steam, Discord are not open source

#### Windows:

- Windows is a paid OS
- Windows has a polished or predefined GUI
- Windows uses an executable .exe or .msi to install and update software

### Distributions

- Popular distros based on Linux: Debian, Arch, RedHat, OpenSUSE, Slackware, Ubuntu
- These popular distros further have child OS
  - Debian: Ubuntu, Linux Mint, Kali, ParrotOS, PopOS, Elementary OS
  - Arch Linux: Arch, EndeavourOS, Garuda, CachyOS, Manjaro
  - Red Hat / Fedora:
    - Red Hat
    - Fedora
    - Asahi
  - Slackware:
    - Slackware
    - Slax
  - SUSE:
    - SUSE Linux Enterprise
    - OpenSUSE
- Linux uses package managers to handle installation, remove and update packages
  - DPKG --> Debian package management system
  - RPM --> Red hat package manager
  - Pacman --> Arch, Cachyos
  - Zypper --> OpenSUSE

### Real-World Applications of Linux
**Enterprise Servers:**

- Most of the enterprise servers are hosted on Linux based distributions
- Organizations use Linux for its security, performance and lower cost of ownership

**Super Computers:**

- Linux OS is used in super computers

**Cloud Computing:**

- AWS, Microsoft Azure and Google Cloud Platform use Linux for data centers

### Architecture and Kernel

- Kernel is a core part of any computer or device
- Kernel manages the system's resources and communicates with Hardware
- When a device is turned on, kernel is loaded into the memory first
- Every OS distributor has it's own kernel, windows, Linux and android.
- Windows uses the Windows NT kernel; Linux distributions share the Linux kernel; Android also uses the Linux kernel.
- Kernel is responsible for memory management, disk management and task management

### Boot Process

In Linux, there are 6 stages of booting process

**1. BIOS / UEFI**

BIOS (Basic Input/Output system) - older systems

UEFI (Unified Extensible Firmware Interface) - modern systems

- BIOS or UEFI is the first code loaded when a computer powers on
- BIOS checks and initializes hardware like RAM, CPU and storage devices are working fine
- Then it loads the Bootloader into MR (Master Boot Record for BIOS) or EFI Partition (UEFI)

**2. Bootloader (GRUB)**

- GRUB (Grand Unified Bootloader) is most common bootloader in Linux
- GRUB is responsible for loading Linux kernel into memory
- If multipe OS are installed, the bootloader shows a selection menu

**3. Linux kernel**

- Initializes hardware via drivers
- Starts the first process: init or systemd

**4. Init / Systemd**

- Starts user processes and services
- Older systems: /sbin/init
- Modern systems: systemd

**5. Runlevel / Target reached**

- Starts necessary services (network, login, GUI)

**6. Login prompt**

- User logins via terminal or gui
- Shell or Desktop environment starts

**Full boot flow summary**

BIOS/UEFI --> Bootloader (GRUB) --> Kernel --> init/systemd --> Services --> Login prompt

### Terminal and Shell

- Terminal is a GUI (Graphical User Interface)
- Shell is the command processor

Terminal is used to input commands and display outputs. The shell is responsible for executing those commands.

Example: Type command in terminal --> Shell executed --> Terminal displays output

- Common shells:
  - Bash - Bourne Again Shell
  - Zsh - Z Shell
  - Fish - Friendly interactive shell

### Components of Linux

Linux based os has:

- Hardware - CPU, RAM, hard disk, mother board, network devices
- Kernel - Manages hardware, memory, processes and devices
- Shell - Provides command-line interface to interact with the OS
- System Libraries – Provide functions that applications use to interact with system services.
- System Utilities – Tools used to manage and maintain the system
- Applications – Browsers, editors, media players, etc.
- System Services – Background processes that provide services such as networking, logging and scheduling.

> **Note:** The shell, utilities and applications run in user space, while the kernel operates in kernel space.

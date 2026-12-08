---
title: CLI
---
# File & Directory

### ls command
#### list files is current directories
```shell
ls
```


#### list all files including hidden files
```shell
ls -la
```


```bash
#list files and directories
ls

# list all files including hidden files with details
ls -la


# list with human redable file sizes
ls -lh


# list files sotred by modification time
 ls -l --time=modified --sort=time
 or
 ls -l --time=modified --sort=modified
 or
 ls -ltc --time=modification  #kali os


# list files sotred by creation time
ls -l --time=created --sort=time
or
ls -ltc --time=creation  #kali os

# list files sotred by accessed time
ls -l --time=accessed --sort=time
or
ls -ltc --time=access  #kali os

# list files sotred by changed time
ls -l --time=changed --sort=time


 # list recursively (subdirectories)
 ls -R

 # list recursively (subdirectories including hidden directories or files)
 ls -lRa

 # list only .txt files
 ls *.txt
```

### cd- change directory

```bash
# go to home directory
cd

# go to specific directory
cd Downloads/Wallpaper

# go to parent directory
cd ..

# go to previous directory
cd -

# go to home directory
cd ~

# go to specific directory when there is space between folder name
cd "Documents/random files"
```

### pwd- present working director

```bash
pwd
```

### mkdir - make directory or folder

```bash
# create a directory
mkdir dir

# create nested directories
mkdir -p parentdir/subdir

# create directory with specific permissions
mkdir -m 755 dirname

# create hidden directory
mkdir .dirname

# create hidden sub directory
mkdir -p secure/.passperos

```

### touch - Create Empty File

```bash
#create empty file
touch filename

#create multiple files
touch file1 file2

# update access time of file or dir
touch -a filename

# update modification time of file or dir
touch -m filename
```

### file - Identify file type

```bash
# indentify file type
file document.txt

# identify image type
file photo.jpg

# identify multiple files
file file1.txt file2.pdf file3.png

# check file type recursively
file *
```

### cp - copy files and directories

```bash
# copy contents of file 1 to file 2
cp file1 file2

# copy contents of dir1 to dir 2 recursively
cp -r dir1 copydir

# copy with verbose output
cp -v file1.txt file2.txt

# preserve permission and timestamp
cp -p file1 file2

# interactive copy (prompt before overwrite)
cp -i file1 file2

```

### mv - move or rename files

```bash
# Rename file1 to file2
mv file1 file2

# Move file to directory
mv file1 /path/dir

#Interactive move
mv -i file1 file2

#Verbose move
mv -v file1 file2
```

### rm - Remove files

```bash
# Remove fie
rm filename

#Remove directory recursively
rm -r dirname

# Force remove ( no confirmation)
rm -f filename

#Interactive remove
rm -i filename

#Verbose remove
# rm -v filename
```

### find - Find file

```bash
#Find .txt files in current directory
find . -name "*.txt"

# find files owned by user
find /home -user username

# find files larger than 100MB
find . -size +100M

# find files modified in last 7 days
find . -mtime -7

# find and remove files
find . -type f -exec rm {} \;

```

### dirname - Extract directory path

```bash
# get directory path or a parent directory of file
dirname /home/user/dir1/dir2/file1.txt

# get parent directory
dirname /home/user/dir1/dir2/file1.txt

# store result in variable0202

DIR=$(dirname/home/username/file.txt)
echo "$DIR"

```

### rmdir - Remove directory

```bash
# remove empty directory
rmdir dirname

# remove directory and parent if any
rmdir -p dir1/dir2
```

### basename - Extract filename from path

```bash
# extract filename
basename /home/username/documents/file.txt

# remove extension
basename /home/username/file.txt .txt

# extract filename from variable
basename "$HOME/Documents/report.pdf"
```

### realpath - Display absolute path

```bash
#show absolute path
realpath file.txt

# resolve directory path
realpath Documents

# resolve symbolic links
realpath link.txt
```

### readlink - Display symbolic link target

```bash
# show link target
readlink mylink

# display absolute resolved path
readlink -f mylink

# display canonical path
readlink -e mylink
```

### install - Copy files and set permissions

```bash
# Copy file with default permissions
install file.txt /tmp/file.txt

# Copy with permissions 755
install -m 755 script.sh /usr/local/bin/script.sh

# Create directory
install -d /tmp/mydirectory

# Copy with specific owner and group (requires privileges)
sudo install -o root -g root -m 644 file.txt /etc/file.txt
```

### ln - Create hard links

```bash
ln
```

### stat - Display deep underlying file

```bash
stat
```

### tree - List contents of directories in a tree-like visual format.

```bash
tree
```

### mv - hide or unhide file

```bash
# to hide files, add . infront of file or folders
# hide file
mv file2 .file2

# unhide file
mv .file file

# see hidden files
ls -a

# to hide a folder
mv "Documents/userdata" "Documents/.userdata"

# to unhide folder
mv "Documents/.userdata" "Documents/userdata"
```

---

# Text processing & filtering

### grep - search text

```bash
# search for pattern
grep "pattern" file.txt

# case - insensitive search
grep -i "pattern" file.txt

# recursive search
grep -r "pattern" directory/

# invert match
grep -v "pattern" file.txt

# show line numbers
grep -n "pattern" file.txt
```

### sort - sort lines

```bash
# Sort alphabetically
sort file.txt

# sort numerically
sort -n file.txt

# reverse sort
sort -r file.txt

# remove duplicates
sort -u file.txt
```

### uniq - Remove Duplicates

```bash
# Remove consecutive duplicates
uniq file.txt

# Count occurrences
uniq -c file.txt

# Show only duplicates
uniq -d file.txt
```

### cut - extract sections from lines

```bash
# extract first field name in file
cut -d: -f1 /etc/passwd

# extract first 10 characters
cut -c-10 filename

# extract 2nd and 4th fields
cut -f2,4 filename
```

### split - split files

```bash
# spit file into 1000 line chunks
split -l 1000 file.tx

# split filt into size
split -b 1M file.txt

# split into 5 equal parts
split -n 5 file.txt
```

### nl- Number lines

```bash
# number all lines
nl filename

# number non empty lines
nl -b a filename

# use colon as a speratpr
nl -s ":" filename
```

### tr - Translate characters

```bash
# convert to uppercase
tr 'a-z' 'A-Z' < file

# delete digits in a file
tr -d '0-9' < file

# squeeze multiple spaces
tr -s ' ' < file
```

### awk - Powerful pattern scanning and text processing language.

```bash
awk
```

### sed - stream editor for filtering and replacing text on the fly

```
sed
```

### wc - Count lines, words, and characters in a file.

```bash
wc
```

### diff - Compare files line by line to find differences.

```bash
diff
```

---

# File Viewing & Editing

### cat - Concatenation and Display Files

```
# Display file content
cat filename

# Display multiple files
cat file1 file2

# Create file with input
cat > filename

# appendd to file
cat >> filename

# display with line numbers
cat -n filename
```

### tac - reverse cat

```
# display file content in reverse order
tac filename
```

### head - displaying first lines of file

```bash
# display first 10 lines of file
head filename

# display first 20 lines of file
head -n 20 filename

# display first 100 lines of file
head -c 100 filename
```

### tail - displaying end of file

```bash
# display last 10 lines of file
tail filename

# display last 20 lines
tail -n 20 filename

# display last 100 lines in fike
tail -c 100 filename

# follow file (real-time  updates)
tail -f filename
```

### more - page through file

```bash
# displaying file page by page
more filename

# display data in file start at pattern
more -p "pattern" file
```

### less - advanced file viewer

```bash
# display file with navigation
less filename

# display file with line numbers
less -N filename

# display file with color support
less -R filename
```

# System monitoring & Information

### top - Process Monitor

```bash
# interactive process vviewer
top

# Monitor specific process
top -p PID

# monitor specific user's process
top -u username

# update 5 times then exit
top -n 5
```

### htop - enhanced process viewer

```bash
# interactive process viewer (needs installation)
htop

# monitor specific user
htop -u usernam

# monitor specific processes
thop -p PID1, PID2
```

### uptime - system uptime

```bash
#show uptime and load average
uptime
```

### lscpu -CPU information

```bash
# display cpu architecture information
lscpu

# display in hex format
lscpu -x
```

### free memory usage

```bash
# display memory usage
free
# human-redable format
free -h

#update every 5 seconds
free -s 5

# show total line
free -t
```

### ps - process status

```bash
# show all processes
ps aux

# show all processes (alternative format)
ps -ef

# show specific process
ps - PID

# show user's processes
ps -u username

# find specific process
ps aux | grep process
```

### whoami - current user

```bash
# display current username
whoami
```

# Compression & Archiving

### tar - Tape Archive

```bash
# create archive
tar -cvf archive.tar files/

# extract archive
tar -xvf archive.tar

# create compressed archive
tar -czvf archive.tar.gz files/

# extract compressed archive
tar -xzvf archive.tar.gz

# list archive contents
tar -tvf archive.tar
```

### gzip - compress files

```bash
# compress file (creates filename.gz)
gzip filename

# decompress files
gzip -d filename.gz

# list compression info
gzip -l filename.gz

# maximum compression size
gzip -9 filename
```

### gunzip - decompress files

```bash
# decompress file
gunzip filename.gz

# list compression info
gunzip -l filename.gz
```

### zip - create ZIP archive

```bash
# create zip archive
zip archive.zip file1 file2

# create recursive zip
zip -r archive.zip dirname/

# create encrypted zip
zip -e archive.zip files/

# list archive contents
zip -l archive.zip
```

### unzip - extract zip archive

```bash
# extract zip file
unzip archive.zip

# list archive contents
unzip -l archive.zip

# extract to specific directory
unzip -d directoryname archive.zip
```

### bzip2 - block sorting compressor

```bash
# compress file (creates filename.bz2)
bzip2 filename

# decompress file
bzip2 -d filename.bz2

# test compressed file
bzip2 -t filename.bz2
```

# Networking

### ping - test networking connectivity

```bash
# ping host
ping google.com

# ping n number of times ( 4 in example)
ping -c 4 google.com

# ping every 2 seconds
ping -i 2 google.com

# ping with 1000-byte packets
ping -s 1000 google.com
```

### ifconfig - network interface config

```bash
# show all interfaces
ifconfig

# show specific interfaces
ifconfig eth0

# enable interface
ifconfig eth0 up

# disable interface
ifconfig eh0 down
```

### ip - IP command

```bash
# show IP addresses
ip addr

# show network interfaces
ip lin

# show routing table
ip route

# add ip address
ip addr 192.168.1.100/24 dev eth0
```

### hostname - show/set hostname

```bash
# show current hostname
hostname

# show fully qualified hostname
hostname -f

# show IP addrss
hostname -i
```

### netstat - network statistics

```bash
# show listening ports
netstat - tuln

# show all connections
netstat -an

# show interface statistics
netstat -i

# show routing table
netstat -r
```

### nc - Netcat

```bash
# listen on port 8080
nc -l 8080

# connect to hostname on port 80
nc hostname 80

# scan ports 20-30
nc -z hostname 20-30

# verbose connection
nc -v hostname 80
```

### nslookup - name server lookup

```bash
lookup domain
nslookup google.com

# reverse lookup
nslookup 8.8.8.8

# look up mx records
nslookup -type=mx google.com
```

### ssh - Secure Shell

```bash
# connect to remote host
ssh user@hostname

# connect on specific port
ssh -p 2222 user@hostname

# enable X11 forwarding
ssh -X user@hostname
```

### scp - secure copy

```bash
# copy file to remote host
scp file.txt user@host:/path/

# copy file from remote host
scp user@host:/path/file.txt .

# copy directory
scp -r dir/ user@host:/path/
```

### rsync - Remote sync

```bash
# sync directories
rsync -av source/ dest/

# sync to remote host
rsync -avz source/ user@host:dest/

# sync with deletion
rsync -av --delete source/ dest/
```

---

# User & Group management

### who -show logged-in users

```bash
# show logged-in users
who

# show with headers
who -H

# show current user count only
who -q
```

### groups - show user groups

```bash
# show current user's groups
groups

# show specific user's groups
groups username
```

### passwd - change password

```bash
# change current user's password
passwd

# change specific user's password
passwd username

# lock user
passwd -l username

# unlock user account
passwd -u username
```

### finger - user information

```bash
# show current user info
finger

# show specific user info
finger username
```

id - user /Group IDs

```bash
# show current user's IDs
id

# show specific user's IDs
id username

# show group ID only
id -g

# show user ID only
id -u
```

### user add - create new user

```bash
useradd
```

### usermod - modify existing users

```bash
usermod
```

chgrp - change the group ownership of file

```bash
chgrp
```

---

# Process Management

### kill - terminate process

```bash
# send SIGTERM to process
kill PID

# force kill process
kill -9 PID

# list all signals
kill -l

# send SIGHUP signal
kill -HUP PID

```

### killall - kill by name

```bash
#kill all processes by name
killall processname

# force kill by name
killall -9 PD

# kill user's processes
killall -u username processname

```

### nice - set process priority

```bash
# run command with nice value 10
nice -n 10 command

# run command with nice value 10
nice command
```

### renice - change process priority

```bash
# change process priority to 10
renice 10 PID

# change process priority by -5
renice -n 5 -p PID
```

### jobs - list background jobs

```bash
# list background jbs
jobs

# list with process IDs
jobs -l

# list running jobs only
jobs -r
```

### bg - Background jobs

```bash
# continue stopped job in background
bg

# continue job number 1 to background
bg %1
```

### fg - Background jobs

```bash
# bring background job to forground
fg

# bring job number 1 to forground
fg %1
```

# Disk & File system

### mount - mount file systems

```bash
# show mounted filesystems
mount


# mount device to directory
mount /dev/sda1 /mnt

# mount NFS share
mount -t nfs server:share /mnt
```

### umount - unmount file systems

```bash
# unmount directory
unmount /mnt

# unmount device
unmount /dev/sda1

# force unmount
unmount -f /mnt
```

### lsblk - list block devices

```bash
# list all block devices
lsblk

# show filesystem information
lsblk -f

# show specific columns
lsblk -o NAME,SIZE,TYPE
```

### fdisk - partition table manipulator

```bash
# list all partitions
fdisk -l

# edit partition table
fdisk /dev/sda
```

### df - disk space

```bash
# display disk space
df

# display disk space in human redable format
df -h

# show inode information
df -i

# show filesystem type
sf -T

```

### du - disk usage

```bash
# show directory sizes
du

# show directory sizes in human redable format
du -h

# show total size of directory
du -s dirname

# show sizes of all files
du -a

# limit depth to 2 levels
du --max-depth=2
```

---

# Text editors

### nano - simple text editors

```bash
# edit file
nano filename

# disable word wrapping
nano -w filename

# show cursor position
nano -c filename
```

### vim - advanced text editor

```bash
# edit file
vim filename

# read-only mode
vim -R filename

# open at line number n
vim +10 filename

# open with line numbers
vim -c "set number"
```

---

# Scripting & Environment

### echo - Display text

```bash
# display text
echo "Hello Text"

# display environment variable
echo $PATH

# interpret escape sequences
echo -e "Line1\nLine2"

# suppress newline
echo -n "No newline"
```

### printenv - print environment variables

```bash
# print all environment variables
printenv

# print specific variable
printenv PATH
```

### export - set environment variables

```bash
# set environment variable
export VAR=value

# add to path
export PATH=$PATH:/new/path


# list all exported values
export -p
```

### env - Run command with environment

```bash
# print environment
env

# run command with variable
env VAR=value command

# run with clean environment
env -i command
```

### alias - create command aliases

```bash
# create alias
alias ll='ls -la'

# list all aliases
alias

# remove alias
unalias ll
```

### history - command history

```bash
# show command history
history

# show last 10 commands
history 10

# clear history
history -c

# execute command number n
!n
```

### which - locate command

```bash
# show command location
which command

# show all locations
which -a command
```

### source

```bash
source
```

### clear

```bash
clear
```

---

# Download & data trasfer

### curl - transfer data

```bash
# download webpage
curl http://example.com

# download file
curl -O http://example.com/file.txt

# POST data
curl -X POST -d "data" http://example.com
```

### wget - retrive files

```shell
# Download file
wget http://example.com/file.txt

# Continue download
wget -c http://example.com/file.txt

# Recursive download
wget -r http://example.com
```

# Performance & security

### chmod

```bash
# change file read, write and execute permissions
chmod

# change file and directory ownership
chown

# execute a command with super (root) privilages
sudo

# switch to another user
su
```

### System & Service Management

```bash
# start, stop. enable or disable background services
systemctl

# query and view system service logs
journalctl

# print the kernel ring buffer to check hardware initialization
dmesg

# power off
shutdown

# restart
reboot
```

---

```shell
pwd
```

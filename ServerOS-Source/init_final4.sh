#!/bin/sh
mount -t proc proc /proc
mount -t sysfs sys /sys
mount -t devtmpfs dev /dev
hostname ServerOS
export HOME=/root
export USER=root
export PS1='Server# '
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
export TERM=linux
exec 0</dev/tty0
exec 1>/dev/tty0 2>&1
stty sane
stty echo
stty icrnl
stty opost
clear
echo "========================================"
echo "       ServerOS Linux v1.0"
echo "========================================"
echo ""
echo "Welcome to ServerOS Linux Server"
echo "Commands: help, edit, fex, myos-info"
echo ""
# Use setsid to get a proper controlling terminal
setsid /bin/bash --rcfile /root/.bashrc -c 'stty echo; exec bash --rcfile /root/.bashrc -i' </dev/tty0 >/dev/tty0 2>&1
" path="C:\Users\fredd\myos\init_final4.sh
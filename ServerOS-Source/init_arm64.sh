#!/bin/sh
mount -t proc proc /proc
mount -t sysfs sys /sys
mount -t devtmpfs dev /dev
hostname ServerOS
export HOME=/root
export USER=root
export PS1='\W/Server# '
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
export TERM=linux
exec 0</dev/tty0
exec 1>/dev/tty0 2>&1
stty sane
stty echo
stty -ixon
clear
echo "========================================"
echo "       ServerOS Linux ARM64 v1.2"
echo "========================================"
echo ""
echo "Welcome to ServerOS Linux Server (ARM64)"
echo "Commands: fex, edit, server-info"
echo ""
exec /bin/bash --norc --noprofile -i
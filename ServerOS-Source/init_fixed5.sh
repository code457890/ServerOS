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
stty sane
stty echo
clear
echo "========================================"
echo "       ServerOS Linux v1.0"
echo "========================================"
echo ""
echo "Welcome to ServerOS Linux Server"
echo "Commands: help, edit, fex, myos-info"
echo ""
exec /bin/bash --rcfile /root/.bashrc -i
" path="C:\Users\fredd\myos\init_fixed5.sh
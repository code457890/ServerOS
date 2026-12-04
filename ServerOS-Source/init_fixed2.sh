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
clear
echo "========================================"
echo "       ServerOS Linux"
echo "========================================"
echo ""
sleep 2
clear
exec /bin/bash -l
" path="C:\Users\fredd\myos\init_fixed2.sh
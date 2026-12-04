#!/bin/sh
export PATH=/bin:/sbin:/usr/bin:/usr/sbin

echo "=== ServerOS ==="

mount -t proc proc /proc
mount -t sysfs sys /sys
mount -t devtmpfs dev /dev

echo "Mounting root filesystem from initramfs..."
mkdir -p /newroot
if [ ! -b /dev/loop0 ]; then
    mknod /dev/loop0 b 7 0 2>/dev/null
fi
losetup /dev/loop0 /rootfs.squashfs 2>&1
mount -t squashfs /dev/loop0 /newroot 2>&1

if [ ! -x /newroot/usr/bin/bash ]; then
    echo "Failed! Dropping to shell..."
    exec /bin/sh
fi

echo "Root filesystem mounted!"

mkdir -p /newroot/proc /newroot/sys /newroot/dev
mount --move /proc /newroot/proc
mount --move /sys /newroot/sys
mount --move /dev /newroot/dev

echo "Switching root..."
exec switch_root /newroot /init 2>/dev/null || exec switch_root /newroot /sbin/init 2>/dev/null || exec /bin/sh
" path="C:\Users\fredd\myos\init_selfcontained.sh
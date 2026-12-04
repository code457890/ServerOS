#!/bin/sh
export PATH=/bin:/sbin:/usr/bin:/usr/sbin

echo "=== ServerOS ==="

mount -t proc proc /proc
mount -t sysfs sys /sys
mount -t devtmpfs dev /dev

# Load network drivers
modprobe e1000 2>/dev/null
modprobe vmxnet3 2>/dev/null
modprobe virtio_net 2>/dev/null
modprobe r8169 2>/dev/null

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

echo "Setting up writable overlay..."
mkdir -p /tmp/overlay/upper /tmp/overlay/work
mount -t tmpfs tmpfs /tmp/overlay
mkdir -p /tmp/overlay/upper /tmp/overlay/work
mkdir -p /newroot_rw
mount -t overlay overlay -o lowerdir=/newroot,upperdir=/tmp/overlay/upper,workdir=/tmp/overlay/work /newroot_rw

# Move proc/sys/dev to newroot
mkdir -p /newroot_rw/proc /newroot_rw/sys /newroot_rw/dev
mount --move /proc /newroot_rw/proc
mount --move /sys /newroot_rw/sys
mount --move /dev /newroot_rw/dev

echo "Root filesystem mounted!"

# Set up DNS
echo "nameserver 8.8.8.8" > /newroot_rw/etc/resolv.conf
echo "nameserver 8.8.4.4" >> /newroot_rw/etc/resolv.conf

echo "Switching root..."
exec switch_root /newroot_rw /init 2>/dev/null || exec switch_root /newroot_rw /sbin/init 2>/dev/null || exec /bin/sh
" path="C:\Users\fredd\myos\init_overlay.sh
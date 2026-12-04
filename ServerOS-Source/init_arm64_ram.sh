#!/bin/sh
export PATH=/bin:/sbin:/usr/bin:/usr/sbin
mount -t proc proc /proc
mount -t sysfs sys /sys
mount -t devtmpfs dev /dev
echo "=== ServerOS ARM64 ==="
echo "Waiting for devices..."
sleep 5
mkdir -p /newroot
if [ -f /rootfs.squashfs ]; then
    mount -t squashfs -o loop /rootfs.squashfs /newroot 2>/dev/null
fi
if [ ! -x /newroot/bin/bash ]; then
    mknod /dev/loop0 b 7 0 2>/dev/null
    losetup /dev/loop0 /rootfs.squashfs 2>/dev/null
    mount -t squashfs /dev/loop0 /newroot 2>/dev/null
fi
if [ ! -x /newroot/bin/bash ]; then
    echo "Failed! Dropping to shell."
    exec /bin/sh
fi
echo "Root mounted!"
mkdir -p /newroot/proc /newroot/sys /newroot/dev
mount --move /proc /newroot/proc
mount --move /sys /newroot/sys
mount --move /dev /newroot/dev
exec switch_root /newroot /init
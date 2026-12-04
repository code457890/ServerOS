#!/bin/sh
export PATH=/bin:/sbin:/usr/bin:/usr/sbin

echo "=== ServerOS initramfs ==="

mount -t proc proc /proc
mount -t sysfs sys /sys
mount -t devtmpfs dev /dev

echo "Waiting for devices..."
sleep 5

echo "Block devices:"
ls -la /dev/sr* /dev/hd* /dev/sd* /dev/cdrom /dev/loop* 2>/dev/null
echo "---"

mkdir -p /cdrom
MOUNTED=0
for dev in /dev/sr0 /dev/sr1 /dev/cdrom /dev/hdc /dev/hdd /dev/sda /dev/sdb /dev/scd0; do
    if [ -b "$dev" ]; then
        echo "Trying $dev..."
        mount -t iso9660 -o ro $dev /cdrom 2>/dev/null && { MOUNTED=1; echo "Mounted $dev"; break; }
    fi
done

if [ "$MOUNTED" = "0" ]; then
    echo "Trying all block devices..."
    for dev in /dev/*; do
        if [ -b "$dev" ]; then
            mount -t iso9660 -o ro $dev /cdrom 2>/dev/null && { MOUNTED=1; echo "Mounted $dev"; break; }
        fi
    done
fi

if [ "$MOUNTED" = "0" ]; then
    echo "CD-ROM mount failed!"
    echo "Dropping to shell..."
    exec /bin/sh
fi

echo "CD-ROM mounted. Contents:"
ls /cdrom/

if [ ! -f /cdrom/rootfs.squashfs ]; then
    echo "rootfs.squashfs not found on CD!"
    echo "Dropping to shell..."
    exec /bin/sh
fi

mkdir -p /newroot
if [ ! -b /dev/loop0 ]; then
    mknod /dev/loop0 b 7 0 2>/dev/null
fi

echo "Setting up loop device..."
losetup /dev/loop0 /cdrom/rootfs.squashfs
echo "Mounting squashfs..."
mount -t squashfs /dev/loop0 /newroot

if [ ! -x /newroot/usr/bin/bash ]; then
    echo "Failed to mount squashfs!"
    echo "Trying direct mount..."
    mount -t squashfs -o loop /cdrom/rootfs.squashfs /newroot
    if [ ! -x /newroot/usr/bin/bash ]; then
        echo "Still failed. Dropping to shell..."
        echo "Debug: /newroot contents:"
        ls -la /newroot/ 2>/dev/null
        echo "Debug: proc/filesystems:"
        cat /proc/filesystems 2>/dev/null
        exec /bin/sh
    fi
fi

echo "Root filesystem mounted successfully!"

mkdir -p /newroot/proc /newroot/sys /newroot/dev
mount --move /proc /newroot/proc
mount --move /sys /newroot/sys
mount --move /dev /newroot/dev

echo "Switching root..."
exec switch_root /newroot /init 2>/dev/null || exec switch_root /newroot /sbin/init 2>/dev/null || exec /bin/sh

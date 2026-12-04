init_script = """#!/bin/sh
export PATH=/bin:/sbin:/usr/bin:/usr/sbin

echo "=== ServerOS initramfs ==="

mount -t proc proc /proc
mount -t sysfs sys /sys
mount -t devtmpfs dev /dev

echo "Waiting for devices..."
sleep 3

mkdir -p /cdrom
MOUNTED=0
for dev in /dev/sr0 /dev/sr1 /dev/cdrom /dev/hdc /dev/hdd /dev/sda /dev/sdb /dev/scd0; do
    if [ -b "$dev" ]; then
        echo "Trying $dev..."
        mount -t iso9660 -o ro $dev /cdrom 2>/dev/null && { MOUNTED=1; echo "Mounted $dev"; break; }
    fi
done

if [ "$MOUNTED" = "0" ]; then
    echo "Failed to mount CD-ROM! Trying all block devices..."
    for dev in /dev/*; do
        if [ -b "$dev" ]; then
            mount -t iso9660 -o ro $dev /cdrom 2>/dev/null && { MOUNTED=1; echo "Mounted $dev"; break; }
        fi
    done
fi

if [ "$MOUNTED" = "0" ]; then
    echo "Failed to mount CD-ROM!"
    echo "Available devices:"
    ls /dev/
    echo "Dropping to shell..."
    exec /bin/sh
fi

echo "CD-ROM mounted. Contents:"
ls /cdrom/

mkdir -p /newroot
if [ ! -b /dev/loop0 ]; then
    mknod /dev/loop0 b 7 0 2>/dev/null
fi
echo "Setting up loop device..."
losetup /dev/loop0 /cdrom/rootfs.squashfs 2>&1
echo "Mounting squashfs..."
mount -t squashfs /dev/loop0 /newroot 2>&1

if [ ! -x /newroot/usr/bin/bash ]; then
    echo "Failed to mount root filesystem!"
    echo "Trying direct mount..."
    mount -t squashfs -o loop /cdrom/rootfs.squashfs /newroot 2>&1
    if [ ! -x /newroot/usr/bin/bash ]; then
        echo "Still failed. Dropping to shell..."
        echo "Debug info:"
        cat /proc/filesystems 2>/dev/null
        ls -la /newroot/ 2>/dev/null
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
"""

import os
initramfs_dir = '/home/fredd/minimal-initramfs'
with open(os.path.join(initramfs_dir, 'init'), 'w') as f:
    f.write(init_script)
os.chmod(os.path.join(initramfs_dir, 'init'), 0o755)

os.system('cd /home/fredd/minimal-initramfs && find . | cpio -o -H newc 2>/dev/null | gzip > /tmp/minimal_initramfs.gz')

print('done')
print('initramfs rebuilt')
"""

open('/home/fredd/minimal-initramfs/init', 'w').write(init_script)
import os
os.chmod('/home/fredd/minimal-initramfs/init', 0o755)
print('done')
print('initramfs updated')

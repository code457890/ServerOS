init_script = """#!/bin/sh
# Minimal initramfs for ServerOS
echo "=== ServerOS initramfs ==="

# Mount essential filesystems
mount -t proc proc /proc
mount -t sysfs sys /sys
mount -t devtmpfs dev /dev

echo "Waiting for devices..."
sleep 5

# Find and mount CD-ROM
mkdir -p /cdrom
MOUNTED=0
for dev in /dev/sr0 /dev/sr1 /dev/cdrom /dev/hdc /dev/hdd /dev/sda /dev/sdb; do
    if [ -b "$dev" ]; then
        echo "Trying $dev..."
        mount -t iso9660 -o ro $dev /cdrom 2>/dev/null && { MOUNTED=1; echo "Mounted $dev"; break; }
    fi
done

if [ "$MOUNTED" = "0" ]; then
    echo "Failed to mount CD-ROM!"
    echo "Available devices:"
    ls /dev/
    echo "Dropping to shell..."
    exec /bin/sh
fi

echo "CD-ROM mounted. Contents:"
ls /cdrom/

# Mount squashfs using loop device
mkdir -p /newroot
echo "Setting up loop device..."
losetup /dev/loop0 /cdrom/rootfs.squashfs 2>&1
echo "Mounting squashfs..."
mount -t squashfs /dev/loop0 /newroot 2>&1

# Check if mount succeeded
if [ ! -x /newroot/usr/bin/bash ]; then
    echo "Failed to mount root filesystem!"
    echo "Trying direct mount..."
    mount -t squashfs -o loop /cdrom/rootfs.squashfs /newroot 2>&1
    if [ ! -x /newroot/usr/bin/bash ]; then
        echo "Still failed. Dropping to shell..."
        exec /bin/sh
    fi
fi

echo "Root filesystem mounted successfully!"

# Move mounts
mkdir -p /newroot/proc /newroot/sys /newroot/dev
mount --move /proc /newroot/proc
mount --move /sys /newroot/sys
mount --move /dev /newroot/dev

# Switch root
echo "Switching root..."
exec switch_root /newroot /init 2>/dev/null || exec switch_root /newroot /sbin/init 2>/dev/null || exec /bin/sh
"""

import os
initramfs_dir = '/home/fredd/minimal-initramfs'
with open(os.path.join(initramfs_dir, 'init'), 'w') as f:
    f.write(init_script)
os.chmod(os.path.join(initramfs_dir, 'init'), 0o755)

# Rebuild initramfs
os.system('cd /home/fredd/minimal-initramfs && find . | cpio -o -H newc 2>/dev/null | gzip > /tmp/minimal_initramfs.gz')

print('done')
print('initramfs rebuilt')
print(open(os.path.join(initramfs_dir, 'init')).read()[:100])

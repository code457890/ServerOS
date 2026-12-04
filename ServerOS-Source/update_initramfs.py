import os

initramfs_dir = '/home/fredd/minimal-initramfs'

# Update /init
init_script = '''#!/bin/sh
# Minimal initramfs for ServerOS
# Mount essential filesystems
mount -t proc proc /proc
mount -t sysfs sys /sys
mount -t devtmpfs dev /dev

# Wait for CD-ROM
sleep 3

# Find and mount CD-ROM
mkdir -p /cdrom
for dev in /dev/sr0 /dev/cdrom /dev/hdc /dev/scd0 /dev/sda; do
    if [ -b "$dev" ]; then
        mount -t iso9660 -o ro $dev /cdrom 2>/dev/null && break
    fi
done

# Mount squashfs using loop device
mkdir -p /newroot
losetup /dev/loop0 /cdrom/rootfs.squashfs 2>/dev/null
mount -t squashfs /dev/loop0 /newroot 2>/dev/null

# Check if mount succeeded
if [ ! -x /newroot/usr/bin/bash ]; then
    echo "Failed to mount root filesystem!"
    echo "Dropping to shell..."
    exec /bin/sh
fi

# Move mounts
mkdir -p /newroot/proc /newroot/sys /newroot/dev
mount --move /proc /newroot/proc
mount --move /sys /newroot/sys
mount --move /dev /newroot/dev

# Switch root
exec switch_root /newroot /init 2>/dev/null || exec switch_root /newroot /sbin/init 2>/dev/null || exec /bin/sh
'''
with open(os.path.join(initramfs_dir, 'init'), 'w') as f:
    f.write(init_script)
os.chmod(os.path.join(initramfs_dir, 'init'), 0o755)

# Rebuild initramfs
os.system('cd /home/fredd/minimal-initramfs && find . | cpio -o -H newc 2>/dev/null | gzip > /tmp/minimal_initramfs.gz')

print('done')
print('initramfs rebuilt')

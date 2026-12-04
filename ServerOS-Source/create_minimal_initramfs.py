import os, shutil

initramfs_dir = '/home/fredd/minimal-initramfs'
os.makedirs(initramfs_dir, exist_ok=True)

# Create directories
for d in ['bin', 'sbin', 'dev', 'proc', 'sys', 'mnt', 'newroot', 'cdrom']:
    os.makedirs(os.path.join(initramfs_dir, d), exist_ok=True)

# Copy static busybox
shutil.copy('/usr/bin/busybox', os.path.join(initramfs_dir, 'bin/busybox'))
os.chmod(os.path.join(initramfs_dir, 'bin/busybox'), 0o755)

# Create symlinks
for link in ['sh', 'mount', 'umount', 'mkdir', 'mknod', 'sleep', 'cat', 'ls', 'cp', 'mv', 'rm', 'ln', 'chmod', 'chown', 'pivot_root', 'switch_root']:
    linkpath = os.path.join(initramfs_dir, 'bin', link)
    if os.path.exists(linkpath):
        os.remove(linkpath)
    os.symlink('busybox', linkpath)

# Create /init
init_script = '''#!/bin/sh
# Minimal initramfs for ServerOS
# Mount essential filesystems
mount -t proc proc /proc
mount -t sysfs sys /sys
mount -t devtmpfs dev /dev

# Wait for CD-ROM
sleep 2

# Find and mount CD-ROM
mkdir -p /cdrom
for dev in /dev/sr0 /dev/cdrom /dev/hdc /dev/scd0; do
    if [ -b "$dev" ]; then
        mount -t iso9660 -o ro $dev /cdrom 2>/dev/null && break
    fi
done

# Mount squashfs
mkdir -p /newroot
mount -t squashfs -o loop /cdrom/rootfs.squashfs /newroot 2>/dev/null

# Check if mount succeeded
if [ ! -x /newroot/sbin/init ] && [ ! -x /newroot/init ]; then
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

# Create device nodes
os.mknod(os.path.join(initramfs_dir, 'dev', 'console'), 0o622 | 0o020000, os.makedev(5, 1))
os.mknod(os.path.join(initramfs_dir, 'dev', 'null'), 0o666 | 0o020000, os.makedev(1, 3))

print('minimal initramfs created')
print('size:', os.path.getsize(os.path.join(initramfs_dir, 'bin/busybox')))

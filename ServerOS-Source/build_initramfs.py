import os, subprocess

rootfs = '/home/fredd/ubuntu-rootfs'
# Use find with -xdev to avoid crossing filesystem boundaries
# Exclude proc, sys, dev contents
cmd = 'cd %s && find . -xdev -not -path "./proc/*" -not -path "./sys/*" -not -path "./dev/*" | cpio -o -H newc 2>/dev/null | gzip > /tmp/initramfs_gui.gz' % rootfs
# Run as root
result = subprocess.run(['sudo', 'bash', '-c', cmd], capture_output=True, text=True)
print('stdout:', result.stdout[:200])
print('stderr:', result.stderr[:200])
print('returncode:', result.returncode)
# Check size
import os
size = os.path.getsize('/tmp/initramfs_gui.gz')
print(f'Size: {size} bytes ({size/1024/1024:.1f} MB)')
# Fix ownership
subprocess.run(['sudo', 'chown', 'fredd:fredd', '/tmp/initramfs_gui.gz'])
# Verify /init
result2 = subprocess.run(['bash', '-c', 'zcat /tmp/initramfs_gui.gz | cpio -t 2>/dev/null | grep "^init$"'], capture_output=True, text=True)
print('init found:', result2.stdout.strip())

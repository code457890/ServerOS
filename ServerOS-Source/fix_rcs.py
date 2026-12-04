content = '''#!/bin/sh
# System initialization script
mount -a
mkdir -p /dev/pts
mount -t devpts devpts /dev/pts
echo "ServerOS Linux Server" > /etc/motd
hostname ServerOS
echo "Starting ServerOS Linux..."
# Configure network (DHCP)
if [ -x /sbin/udhcpc ]; then
    udhcpc -i eth0 -b -q 2>/dev/null &
fi
# Start dropbear SSH
if [ -x /usr/sbin/dropbear ]; then
    /usr/sbin/dropbear -p 22 &
fi
'''
open('/home/fredd/myos-rootfs/etc/init.d/rcS', 'w').write(content)
import os
os.chmod('/home/fredd/myos-rootfs/etc/init.d/rcS', 0o755)
print('done')
print(open('/home/fredd/myos-rootfs/etc/init.d/rcS').read())

import os

# Update /init to run Xorg directly
init_content = '''#!/bin/sh
mount -t proc proc /proc
mount -t sysfs sys /sys
mount -t devtmpfs dev /dev
hostname ServerOS
export HOME=/root
export USER=root
export DISPLAY=:0
export PS1='Server# '
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
export TERM=linux
# Start X11 with openbox on tty7
if [ -x /usr/bin/startx ]; then
    startx -- :0 vt7 > /tmp/xorg.log 2>&1 &
fi
exec /bin/bash -l
'''
open('/home/fredd/ubuntu-rootfs/init', 'w').write(init_content)
os.chmod('/home/fredd/ubuntu-rootfs/init', 0o755)
print('done')
print(open('/home/fredd/ubuntu-rootfs/init').read())

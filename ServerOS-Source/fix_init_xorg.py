import os

# Update /init to run Xorg directly with openbox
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
# Start X11 with openbox
if [ -x /usr/bin/Xorg ]; then
    /usr/bin/Xorg :0 vt7 &
    sleep 2
    DISPLAY=:0 /usr/bin/openbox &
fi
exec /bin/bash -l
'''
# But /init needs to be a binary. Let me create a C version instead.
print('done')

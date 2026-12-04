import os

rootfs = '/home/fredd/ubuntu-rootfs'

# Create .xinitrc in /root
root_dir = os.path.join(rootfs, 'root')
os.makedirs(root_dir, exist_ok=True)
with open(os.path.join(root_dir, '.xinitrc'), 'w') as f:
    f.write('exec openbox-session\n')
os.chmod(os.path.join(root_dir, '.xinitrc'), 0o755)

# Create /etc/X11/xinit/xinitrc as fallback
xinit_dir = os.path.join(rootfs, 'etc', 'X11', 'xinit')
os.makedirs(xinit_dir, exist_ok=True)
with open(os.path.join(xinit_dir, 'xinitrc'), 'w') as f:
    f.write('#!/bin/sh\n')
    f.write('exec openbox-session\n')
os.chmod(os.path.join(xinit_dir, 'xinitrc'), 0o755)

# Update /init to set HOME and run startx properly
init_content = '''#!/bin/sh
mount -t proc proc /proc
mount -t sysfs sys /sys
mount -t devtmpfs dev /dev
hostname ServerOS
export HOME=/root
export USER=root
export DISPLAY=:0
export PS1='Server# '
# Start X11
if [ -x /usr/bin/startx ]; then
    startx -- :0 vt7 &
fi
exec /bin/bash -l
'''
# But /init needs to be a binary, not a script. Let me use the compiled version.
# Actually, let me just update the C init to set HOME env var.
print('done')
print(open(os.path.join(root_dir, '.xinitrc')).read())

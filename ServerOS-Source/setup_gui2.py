import os

rootfs = '/home/fredd/ubuntu-rootfs'

# Create .xinitrc
os.makedirs(os.path.join(rootfs, 'root'), exist_ok=True)
with open(os.path.join(rootfs, 'root', '.xinitrc'), 'w') as f:
    f.write('exec openbox-session\n')
os.chmod(os.path.join(rootfs, 'root', '.xinitrc'), 0o755)

# Create rcS
rcs = os.path.join(rootfs, 'etc', 'init.d', 'rcS')
content = '''#!/bin/sh
mount -a
mkdir -p /dev/pts
mount -t devpts devpts /dev/pts
hostname ServerOS
echo "ServerOS Linux Server" > /etc/motd
# Network
if [ -x /sbin/udhcpc ]; then
    udhcpc -i eth0 -b -q 2>/dev/null &
fi
# Start X11
if [ -x /usr/bin/startx ]; then
    startx -- :0 vt7 &
fi
'''
with open(rcs, 'w') as f:
    f.write(content)
os.chmod(rcs, 0o755)

# Set profile
profile = os.path.join(rootfs, 'etc', 'profile')
s = open(profile).read()
if "PS1=" not in s:
    s += "\nexport PS1='Server$ '\n"
else:
    import re
    s = re.sub(r"export PS1=.*", "export PS1='Server$ '", s)
open(profile, 'w').write(s)

print('done')
print(open(os.path.join(rootfs, 'root', '.xinitrc')).read())
print('---rcS---')
print(open(rcs).read())

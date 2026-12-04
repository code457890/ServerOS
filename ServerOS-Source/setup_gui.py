import os

rootfs = '/home/fredd/ubuntu-rootfs'

# Create .xinitrc
os.makedirs(os.path.join(rootfs, 'root'), exist_ok=True)
with open(os.path.join(rootfs, 'root', '.xinitrc'), 'w') as f:
    f.write('exec openbox-session\n')

# Create startup script
initd = os.path.join(rootfs, 'etc', 'init.d')
os.makedirs(initd, exist_ok=True)
with open(os.path.join(initd, 'startx'), 'w') as f:
    f.write('#!/bin/sh\n')
    f.write('# Start X11 on tty7\n')
    f.write('if [ -x /usr/bin/startx ]; then\n')
    f.write('    startx -- :0 vt7 &\n')
    f.write('fi\n')
os.chmod(os.path.join(initd, 'startx'), 0o755)

# Update rcS to start X
rcs = os.path.join(rootfs, 'etc', 'init.d', 'rcS')
content = open(rcs).read() if os.path.exists(rcs) else ''
if '/etc/init.d/startx' not in content:
    content += '\n# Start GUI\n/etc/init.d/startx\n'
    open(rcs, 'w').write(content)

print('done')
print(open(os.path.join(rootfs, 'root', '.xinitrc')).read())
print('---rcS---')
print(open(rcs).read())

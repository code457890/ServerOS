import re, os
rootfs = '/home/fredd/ubuntu-rootfs'

# Update /init binary? No, /init doesn't set PS1. It's set in /etc/profile.
# Update profile
for p in [os.path.join(rootfs, 'etc/profile'), os.path.join(rootfs, 'etc/profile.d/serveros.sh')]:
    if os.path.exists(p):
        s = open(p).read()
        s = s.replace("export PS1='Server$ '", "export PS1='Server# '")
        open(p, 'w').write(s)
        print(f'Updated {p}')

# Also update /init (it sets PS1 too)
init_path = os.path.join(rootfs, 'init')
if os.path.exists(init_path):
    s = open(init_path).read()
    s = s.replace("export PS1='Server$ '", "export PS1='Server# '")
    open(init_path, 'w').write(s)
    print('Updated init')

# Verify
print(open(os.path.join(rootfs, 'etc/profile')).read())
print('---')
print(open(os.path.join(rootfs, 'init')).read())

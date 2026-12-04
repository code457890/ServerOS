import os, re
rootfs = '/home/fredd/ubuntu-rootfs'

# hostname
with open(os.path.join(rootfs, 'etc/hostname'), 'w') as f:
    f.write('LSOS\n')

# hosts
hosts = open(os.path.join(rootfs, 'etc/hosts')).read()
hosts = hosts.replace('ServerOS', 'LSOS')
open(os.path.join(rootfs, 'etc/hosts'), 'w').write(hosts)

# motd
with open(os.path.join(rootfs, 'etc/motd'), 'w') as f:
    f.write('LSOS Linux Server\n')

# profile
profile = os.path.join(rootfs, 'etc/profile')
s = open(profile).read()
s = s.replace("export PS1='Server$ '", "export PS1='LSOS$ '")
open(profile, 'w').write(s)

# profile.d
pd = os.path.join(rootfs, 'etc/profile.d/serveros.sh')
if os.path.exists(pd):
    s = open(pd).read()
    s = s.replace("export PS1='Server$ '", "export PS1='LSOS$ '")
    open(pd, 'w').write(s)

# rcS
rcs = os.path.join(rootfs, 'etc/init.d/rcS')
s = open(rcs).read()
s = s.replace('ServerOS', 'LSOS')
open(rcs, 'w').write(s)

print('done')
print('hostname:', open(os.path.join(rootfs, 'etc/hostname')).read().strip())
print('motd:', open(os.path.join(rootfs, 'etc/motd')).read().strip())
print('PS1:', [l for l in open(profile).read().split('\n') if 'PS1' in l])

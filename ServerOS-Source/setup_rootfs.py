import os

rootfs = '/home/fredd/ubuntu-rootfs'

# hostname
with open(os.path.join(rootfs, 'etc/hostname'), 'w') as f:
    f.write('ServerOS\n')

# hosts
with open(os.path.join(rootfs, 'etc/hosts'), 'w') as f:
    f.write('127.0.0.1 localhost\n')
    f.write('127.0.0.1 ServerOS\n')

# resolv.conf
with open(os.path.join(rootfs, 'etc/resolv.conf'), 'w') as f:
    f.write('nameserver 8.8.8.8\n')

# profile.d
os.makedirs(os.path.join(rootfs, 'etc/profile.d'), exist_ok=True)
with open(os.path.join(rootfs, 'etc/profile.d/serveros.sh'), 'w') as f:
    f.write("export PS1='Server$ '\n")

# motd
with open(os.path.join(rootfs, 'etc/motd'), 'w') as f:
    f.write('ServerOS Linux Server\n')

print('done')
# Verify
print(open(os.path.join(rootfs, 'etc/hostname')).read().strip())
print(open(os.path.join(rootfs, 'etc/profile.d/serveros.sh')).read().strip())

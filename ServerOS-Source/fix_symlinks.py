import os
rootfs = '/home/fredd/myos-rootfs'
fixed = 0
for dirpath, dirnames, filenames in os.walk(rootfs):
    for name in filenames + dirnames:
        fullpath = os.path.join(dirpath, name)
        if os.path.islink(fullpath):
            target = os.readlink(fullpath)
            if 'myos-rootfs' in target:
                # Convert to relative path within rootfs
                newtarget = '/' + target.split('myos-rootfs/')[-1]
                os.remove(fullpath)
                os.symlink(newtarget, fullpath)
                fixed += 1
print(f'Fixed {fixed} symlinks')
# Verify
print('sbin/init ->', os.readlink(os.path.join(rootfs, 'sbin/init')))
print('bin/sh ->', os.readlink(os.path.join(rootfs, 'bin/sh')))

content = '''#!/bin/sh
mount -t proc proc /proc
mount -t sysfs sys /sys
mount -t devtmpfs dev /dev
hostname ServerOS
export PS1='Server$ '
exec /bin/bash -l
'''
open('/home/fredd/ubuntu-rootfs/init', 'w').write(content)
import os
os.chmod('/home/fredd/ubuntu-rootfs/init', 0o755)
print('done')
print(open('/home/fredd/ubuntu-rootfs/init').read())

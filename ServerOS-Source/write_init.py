content = open('/mnt/c/Users/fredd/myos/init_script.sh').read()
open('/home/fredd/ubuntu-rootfs/init', 'w').write(content)
import os
os.chmod('/home/fredd/ubuntu-rootfs/init', 0o755)
print('done')
print(open('/home/fredd/ubuntu-rootfs/init').read())

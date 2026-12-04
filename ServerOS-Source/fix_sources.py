content = """deb http://archive.ubuntu.com/ubuntu noble main universe multiverse
deb http://archive.ubuntu.com/ubuntu noble-updates main universe multiverse
"""
open('/home/fredd/ubuntu-rootfs/etc/apt/sources.list', 'w').write(content)
print('done')
print(open('/home/fredd/ubuntu-rootfs/etc/apt/sources.list').read())

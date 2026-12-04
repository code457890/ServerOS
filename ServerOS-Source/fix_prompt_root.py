for p in ['/home/fredd/ubuntu-rootfs/etc/profile', '/home/fredd/ubuntu-rootfs/etc/profile.d/serveros.sh']:
    s = open(p).read()
    s = s.replace("export PS1='LSOS# '", "export PS1='root# '")
    open(p, 'w').write(s)
    print(f'Updated {p}')
print(open('/home/fredd/ubuntu-rootfs/etc/profile.d/serveros.sh').read())

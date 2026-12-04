# Fix both profile files
for p in ['/home/fredd/myos-rootfs/etc/profile', '/home/fredd/myos-rootfs/etc/profile.d/myos.sh']:
    s = open(p).read()
    s = s.replace("export PS1='ServerOS$ '", "export PS1='Server$ '")
    open(p, 'w').write(s)
    print(f'Updated {p}')

# Verify
print(open('/home/fredd/myos-rootfs/etc/profile').read())
print('---')
print(open('/home/fredd/myos-rootfs/etc/profile.d/myos.sh').read())

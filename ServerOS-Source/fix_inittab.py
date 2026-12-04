p = '/home/fredd/myos-rootfs/etc/inittab'
s = open(p).read()
s = s.replace('::askfirst:/bin/sh', '::askfirst:/bin/sh -l')
open(p, 'w').write(s)
print('done')
print(open(p).read())

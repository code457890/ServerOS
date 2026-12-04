p = '/home/fredd/ubuntu-rootfs/etc/profile.d/serveros.sh'
s = open(p).read()
s = s.replace("Server#", "LSOS#")
open(p, 'w').write(s)
print(open(p).read())

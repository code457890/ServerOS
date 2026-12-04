p = '/home/fredd/myos-rootfs/etc/profile.d/myos.sh'
s = open(p).read()
s = s.replace("export PS1='\\u@\\h:\\w\\$ '", "export PS1='ServerOS$ '")
open(p, 'w').write(s)
print('done')
print(open(p).read())
